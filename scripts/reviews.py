#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["google-auth", "requests"]
# ///
"""data/reviews.toml 에 아직 없는 4~5점 스토어 리뷰를 찍는다(고르고 번역해 옮기는 건 사람·에이전트 몫).

  scripts/reviews.py            # 모든 앱
  scripts/reviews.py joincut    # 한 앱

App Store 는 ASC API(앱마다 최근 20개), Play 는 개발자 API(최근 7일)와 hub 스크래핑(kr·us·jp)을 합친다.
키가 이 맥에만 있어 CI 빌드에서는 못 돈다 - 로컬에서 돌려 toml 을 커밋한다.
ASC·Play API 받기 실패는 「리뷰 없음」이 아니라 실패로 찍고 끝 코드 1 로 끝난다.
hub 는 0개일 때도 success=false 라 둘을 못 가른다 - 그 앱·나라는 「모름」으로 따로 찍는다(끝 코드는 0).
"""
import json, re, sys, tomllib, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path.home() / 'repository/tools/automation'))
import inbox  # asc_reviews()·play_reviews() 를 같이 쓴다(키 경로도 거기서)

HUB = 'https://hub.mongdaewon.com/api/store/reviews'

apps = tomllib.loads((ROOT / 'data/apps.toml').read_text())['app']
have = {r['id'] for r in tomllib.loads((ROOT / 'data/reviews.toml').read_text()).get('review', [])}
only = sys.argv[1] if len(sys.argv) > 1 else None
apps = [a for a in apps if not only or a['slug'] == only]
if not apps:
	sys.exit(f'앱 없음: {only}')

# ASC 는 번들 id 로 온다. com.mongdaewon.<slug 에서 - 뺀 것> 관례로 맞추고, 안 맞는 번들은 실패로 찍는다(조용히 버리지 않게).
bundle_slug = {f"com.mongdaewon.{a['slug'].replace('-', '')}": a['slug'] for a in apps if a.get('appstore') or a.get('macappstore')}
pkg_slug = {re.search(r'id=([\w.]+)', a['googleplay'])[1]: a['slug'] for a in apps if a.get('googleplay')}

found, fails, unknown = [], [], []

try:
	for r in inbox.asc_reviews():
		if r['pkg'] in bundle_slug:
			found.append({**r, 'slug': bundle_slug[r['pkg']], 'store': 'appstore'})
		elif not only:
			fails.append(f"ASC 번들이 apps.toml 과 안 맞음: {r['pkg']}")
except Exception as e:
	fails.append(f'ASC: {e}')

try:
	rs, errs = inbox.play_reviews(list(pkg_slug))
	fails += [f'Play API {x}' for x in errs if not x.endswith(' 404')]  # 404 = 아직 출시 전
	found += [{**r, 'slug': pkg_slug[r['pkg']], 'store': 'googleplay'} for r in rs]
except Exception as e:
	fails.append(f'Play API: {e}')

for pkg, slug in pkg_slug.items():
	for c in ('kr', 'us', 'jp'):
		q = urllib.parse.urlencode({'store': 'play', 'id': pkg, 'country': c, 'sort': 'recent', 'minRating': 4, 'limit': 50})
		try:
			d = json.load(urllib.request.urlopen(urllib.request.Request(f'{HUB}?{q}', headers={'User-Agent': 'curl/8'}), timeout=60))  # 기본 Python UA 는 403
			if d.get('error'):
				raise RuntimeError(d['error'])
			if not d.get('success'):  # hub 는 0개일 때도 success=false 다 - 없음인지 실패인지 모른다
				unknown.append(f'{pkg} {c}')
				continue
		except Exception as e:
			fails.append(f'hub {pkg} {c}: {e}')
			continue
		found += [{'id': 'play:' + r['id'], 'slug': slug, 'store': 'googleplay', 'rating': r['rating'],
		           'when': r['date'][:10], 'text': (r['title'] + '\n' + r['content']).strip(), 'where': c} for r in d['reviews']]

seen = set()
for r in sorted(found, key=lambda r: (r['slug'], r['when']), reverse=True):
	if r['rating'] < 4 or r['id'] in have or r['id'] in seen:
		continue
	seen.add(r['id'])
	print(f"[{r['slug']}] {r['store']} {r['where']} {r['when']} {'★' * r['rating']}  id={r['id']}")
	print('   ' + r['text'].replace('\n', ' / '))
if not seen:
	print('새 후보 없음')
if unknown:
	print(f"모름(hub 가 0개와 실패를 구분 안 함): {', '.join(unknown)}", file=sys.stderr)
for f in fails:
	print('실패:', f, file=sys.stderr)
sys.exit(1 if fails else 0)
