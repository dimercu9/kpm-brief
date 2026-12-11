// Validate site/index.html: data parses, newest edition matches, script compiles, no href="#".
var fs = require('fs'), path = require('path');
var h = fs.readFileSync(path.join(__dirname, '..', 'site', 'index.html'), 'utf8');
var d = JSON.parse(h.match(/<script id="data"[^>]*>([\s\S]*?)<\/script>/)[1]);
d.sort(function (a, b) { return b.id.localeCompare(a.id); });
var want = process.argv[2], fail = [];
if (want && d[0].id !== want) fail.push('newest edition is ' + d[0].id + ', expected ' + want);
if (/href="#"/.test(h)) fail.push('found href="#"');
try { new Function(h.split('<script>')[1].split('</script>')[0]); } catch (e) { fail.push('script syntax: ' + e.message); }
if (fail.length) { console.error('CHECK FAILED: ' + fail.join('; ')); process.exit(1); }
console.log('check ok: ' + d.length + ' editions, newest ' + d[0].id + ' (' + d[0].storyCount + ' stories)');
