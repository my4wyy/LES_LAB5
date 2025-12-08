const { request } = require('graphql-request');
const fs = require('csv-writer').createObjectCsvWriter;
const { performance } = require('perf_hooks');

const GRAPHQL_URL = 'https://graphqlzero.almansi.me/api';

const QUERIES = [
  { label: 'simples', query: `query { posts(options:{paginate:{page:1,limit:20}}){ data { id title } } }` },
  { label: 'filtrada', query: `query { posts(options:{search:{q:"qui"},paginate:{page:1,limit:20}}){ data { id title } } }` },
  { label: 'id', query: `query { post(id:1){ id title body } }` },
  { label: 'composta', query: `query { post(id:1){ id title comments { data { id name } } } }` }
];

const REPS = 30;

const csv = fs({
  path: 'results_graphql.csv',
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

  for (const q of QUERIES) {
    for (let i = 1; i <= REPS; i++) {
      try {
        const start = performance.now();
        const resp = await request(GRAPHQL_URL, q.query);
        const end = performance.now();

        const time = Math.round(end - start);
        const size = Buffer.byteLength(JSON.stringify(resp));

        rows.push({
          metodo: 'GraphQL',
          api: GRAPHQL_URL,
          consulta: q.label,
          repeticao: i,
          tempo_ms: time,
          tamanho_bytes: size,
          timestamp: new Date().toISOString(),
          nota: '200'
        });

        console.log(`[GQL] ${q.label} #${i}: ${time}ms, ${size} bytes`);

      } catch (err) {
        console.error(`[ERRO GQL] ${q.label} #${i}`);
      }
    }
  }

  await csv.writeRecords(rows);
  console.log('results_graphql.csv gerado!');
})();
