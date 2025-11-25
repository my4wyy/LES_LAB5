# **Lab05S01 — Desenho e Preparação do Experimento**

**GraphQL vs REST — Um experimento controlado**

**Grupo:**

* Gabriel Faria
* João Victor Salim
* Lucas Garcia
* Maisa Pires
* Miguel Vieira

---

# **1. Desenho do Experimento**

## **A. Hipóteses**

**Hipótese nula (H0):**
Não existe diferença significativa no tempo de resposta nem no tamanho das respostas entre consultas GraphQL e REST.

**Hipótese alternativa (H1):**
Consultas GraphQL apresentam **tempo de resposta menor** e **tamanho das respostas menor** quando comparadas às consultas REST.

---

## **B. Variáveis Dependentes**

São as métricas que serão medidas:

1. **Tempo de resposta (ms)**
2. **Tamanho da resposta (bytes ou KB)**

---

## **C. Variáveis Independentes**

São os fatores manipulados no experimento:

1. **Tipo de API:** REST vs GraphQL
2. **Tipo de consulta:** simples e composta

---

## **D. Tratamentos**

* **T1 — REST:** consultas executadas usando endpoints REST tradicionais.
* **T2 — GraphQL:** as mesmas consultas executadas usando sintaxe GraphQL equivalente.

---

## **E. Objetos Experimentais**

Serão utilizadas:

* Uma **API REST** pública ou construída pelo grupo.
* Uma **API GraphQL** equivalente.

Sobre elas, serão feitas consultas do mesmo tipo:

* consulta simples,
* consulta filtrada,
* consulta por ID,
* consulta composta (item + atributos relacionados).

---

## **F. Tipo de Projeto Experimental**

O experimento será um **projeto controlado com medidas repetidas**, pois:

* Os mesmos objetos são testados em REST e em GraphQL.
* O mesmo ambiente será usado para evitar ruído externo.
* A comparação é direta entre tratamentos.

---

## **G. Quantidade de Medições**

Para cada consulta serão realizadas:

* **30 medições em REST**
* **30 medições em GraphQL**

Total aproximado:

4 consultas × 30 repetições × 2 tratamentos = **240 medições**.

---

## **H. Ameaças à Validade**

### **Validade interna**

* Oscilações de rede podem afetar tempos → usar o mesmo computador e mesma rede.
* Cache pode interferir → usar cabeçalhos *no-cache*.

### **Validade externa**

* Resultados podem não representar todas as APIs → uso de apenas um domínio.

### **Validade de construção**

* Implementações REST e GraphQL devem retornar os mesmos dados.

### **Validade estatística**

* Poucas medições poderiam gerar ruído → repetição de 30 execuções mitiga o problema.

---

# **2. Preparação do Experimento**

## **2.1 Ambiente**

O experimento será executado utilizando:

* **Computador pessoal**
* **Sistema operacional:** Windows / macOS / Linux
* **Bibliotecas:**

  * Node.js ou Python
  * Axios / Fetch API para REST
  * `graphql-request` ou Apollo Client para GraphQL
  * Ferramenta para salvar CSV
* **Ferramentas futuras (Sprint 2):** Pandas + Jupyter Notebook ou equivalente

---

## **2.2 Scripts Necessários**

### **Script REST**

* Executa cada endpoint 30 vezes
* Mede tempo de resposta
* Mede tamanho da resposta
* Salva os resultados em CSV

### **Script GraphQL**

* Realiza as mesmas consultas traduzidas para GraphQL
* Mede tempo e tamanho da resposta
* Salva tudo no mesmo formato CSV

---

## **2.3 Consultas**

As consultas escolhidas serão equivalentes em REST e GraphQL:

1. **Consulta simples** — lista de itens
2. **Consulta filtrada** — com parâmetro
3. **Consulta por ID**
4. **Consulta composta** — item + atributos relacionados

---

## **2.4 Estrutura do CSV**

Cada linha registrada seguirá o formato:

| método | consulta | repetição | tempo_ms | tamanho_bytes |
| ------ | -------- | --------- | -------- | ------------- |
| REST   | simples  | 1         | 123      | 4210          |

Isso permitirá análises diretas para RQ1 e RQ2 na Sprint 2.
