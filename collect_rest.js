// collect_rest.js
const axios = require('axios');
const fs = require('csv-writer').createObjectCsvWriter;
const { performance } = require('perf_hooks');

const BASE_URL = 'https://jsonplaceholder.typicode.com';
const ENDPOINTS = [
  { label: 'simples', url: '/posts' },
  { label: 'filtrada', url: '/posts?userId=1' },
  { label: 'id', url: '/posts/1' },
  { label: 'composta', url: '/posts/1/comments' }
];

const REPS = 30;

const csv = fs({
  path: 'results_rest.csv',
  header: [
    {id:'metodo', title:'metodo'},
    {id:'api', title:'api'},
    {id:'consulta', title:'consulta'},
    {id:'repeticao', title:'repeticao'},
    {id:'tempo_ms', title:'tempo_ms'},
    {id:'tamanho_bytes', title:'tamanho_bytes'},
    {id:'timestamp', title:'timestamp'},
    {id:'nota', title:'nota'}
  ]
});

(async () => {
  const rows = [];

  for (const ep of ENDPOINTS) {
    for (let i = 1; i <= REPS; i++) {
      try {
        const start = performance.now();
        const resp = await axios.get(BASE_URL + ep.url, {
          headers: { 'Cache-Control': 'no-cache', 'Pragma': 'no-cache' }
        });
        const end = performance.now();

        const time = Math.round(end - start);
        const size = Buffer.byteLength(JSON.stringify(resp.data));

        rows.push({
          metodo: 'REST',
          api: BASE_URL,
          consulta: ep.label,
          repeticao: i,
          tempo_ms: time,
          tamanho_bytes: size,
          timestamp: new Date().toISOString(),
          nota: resp.status
        });

        console.log(`[REST] ${ep.label} #${i}: ${time}ms, ${size} bytes`);

      } catch (err) {
        console.error(`[ERRO REST] ${ep.label} #${i}`);
      }
    }
  }

  await csv.writeRecords(rows);
  console.log('results_rest.csv gerado!');
})();
