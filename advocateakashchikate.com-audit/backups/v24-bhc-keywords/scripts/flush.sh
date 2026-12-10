set -e
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
B=https://advocateakashchikate.com/wp-json/code-snippets/v1/snippets/27
TS=$(date +%s)
sed "s/1796873831/$TS/g" ../p18/s27.json > s27now.json
curl -s -A "$UA" -X POST -H 'Content-Type: application/json' --data @s27now.json $B | python3 -c "import json,sys;d=json.load(sys.stdin);print('code set',d.get('id'),d.get('active'))"
curl -s -A "$UA" -X POST $B/activate | python3 -c "import json,sys;print('active',json.load(sys.stdin).get('active'))"
curl -s -o /dev/null -w 'home %{http_code}\n' -A "$UA" "https://advocateakashchikate.com/?f=$TS"
curl -s -A "$UA" -X POST $B/deactivate | python3 -c "import json,sys;print('active',json.load(sys.stdin).get('active'))"
curl -s -A "$UA" -X POST -H 'Content-Type: application/json' --data '{"code":"/* removed */"}' $B | python3 -c "import json,sys;d=json.load(sys.stdin);print('code',d.get('code'),d.get('active'))"
curl -s -X POST -H 'Content-Type: application/json' --data '{"purge_everything":true}' https://api.cloudflare.com/client/v4/zones/fef8fcb3e73448adfe8f21fe20a17a65/purge_cache | python3 -c "import json,sys;print('cf',json.load(sys.stdin).get('success'))"
