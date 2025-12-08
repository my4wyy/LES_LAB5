# Relatório Final — GraphQL vs REST: Um Experimento Controlado

## 1. Introdução

A linguagem GraphQL surgiu como alternativa ao modelo tradicional de APIs REST, propondo consultas flexíveis baseadas em schemas que permitem ao cliente solicitar apenas os dados necessários. Em contrapartida, REST baseia-se em endpoints fixos, nos quais cada rota retorna uma estrutura de dados predefinida.

Entretanto, ainda não está claro se GraphQL oferece vantagens de desempenho prático, especialmente no que se refere ao tempo de resposta e ao tamanho das mensagens trafegadas. Diante disso, este experimento busca responder às seguintes perguntas de pesquisa:

**RQ1:** Respostas às consultas GraphQL são mais rápidas que respostas REST?  
**RQ2:** Respostas às consultas GraphQL têm tamanho menor que respostas REST?

As hipóteses definidas foram:

- **H0 (Hipótese Nula):** Não existe diferença significativa no tempo de resposta nem no tamanho das respostas entre REST e GraphQL.
- **H1 (Hipótese Alternativa):** Consultas GraphQL apresentam tempo de resposta menor e tamanho de resposta menor quando comparadas às consultas REST.

---

## 2. Metodologia

### 2.1 Ambiente Experimental

O experimento foi realizado utilizando:

- Computador pessoal com sistema Windows  
- Node.js para execução dos scripts de coleta  
- Python 3.13 com Pandas, SciPy e Matplotlib  
- Rede local estável  
- Execução dos mesmos scripts sempre no mesmo ambiente para evitar ruído externo

### 2.2 Objetos Experimentais

Foram utilizadas duas APIs públicas equivalentes:

- **API REST:** https://jsonplaceholder.typicode.com  
- **API GraphQL:** https://graphqlzero.almansi.me/api  

As consultas foram equivalentes nos dois formatos:

- Consulta simples (lista de itens)
- Consulta filtrada
- Consulta por ID
- Consulta composta (item + atributos relacionados)

### 2.3 Variáveis

**Variáveis Dependentes**  
- Tempo de resposta (ms)  
- Tamanho da resposta (bytes)

**Variáveis Independentes**  
- Tipo de API (REST vs GraphQL)  
- Tipo de consulta (simples, filtrada, id, composta)

### 2.4 Tratamentos

- **T1 — REST:** chamadas via endpoints REST  
- **T2 — GraphQL:** queries equivalentes em GraphQL

### 2.5 Tipo de Projeto

O experimento é um **projeto controlado com medidas repetidas**, pois:

- Os mesmos objetos foram testados em ambos os tratamentos.  
- O mesmo ambiente foi utilizado em todas as medições.  
- A comparação é direta entre REST e GraphQL.

### 2.6 Quantidade de Medições

Para cada uma das quatro consultas:

- 30 medições REST  
- 30 medições GraphQL  

Total: **240 medições**

### 2.7 Ameaças à Validade

**Validade interna:**  
- Oscilações de rede mitigadas usando a mesma máquina e mesma rede  
- Cache desabilitado nos scripts  

**Validade externa:**  
- Resultados limitados à API utilizada  

**Validade de construção:**  
- Garantido que REST e GraphQL retornam dados equivalentes  

**Validade estatística:**  
- Número adequado de repetições (n=30) reduz ruído  

---

## 3. Resultados

A tabela a seguir apresenta os resultados estatísticos obtidos:

| Consulta | Métrica        | Média REST | Média GQL | Diferença (REST–GQL) | Teste           | p-valor                 | Tamanho de efeito |
|----------|----------------|------------|-----------|-----------------------|------------------|--------------------------|-------------------|
| simples  | tempo_ms       | 32.6       | 282.53    | -249.93               | Wilcoxon         | 1.7278603148724103e-06   | 0.8732336624295751 |
| simples  | tamanho_bytes  | 24519      | 1209      | 23310                 | t-test pareado   | 0.0                      | —                 |
| filtrada | tempo_ms       | 42.1       | 238.5     | -196.4                | Wilcoxon         | 1.4873630942821718e-05   | 0.790646926248617 |
| filtrada | tamanho_bytes  | 2425       | 1213      | 1212                  | t-test pareado   | 0.0                      | —                 |
| id       | tempo_ms       | 28.33      | 245.46    | -217.13               | Wilcoxon         | 1.726772765612998e-06    | 0.8732567598774368 |
| id       | tamanho_bytes  | 275        | 275       | 0                     | t-test pareado   | —                        | —                 |
| composta | tempo_ms       | 115.87     | 249.6     | -133.73               | Wilcoxon         | 3.101812399544774e-05    | 0.7605784682803481 |
| composta | tamanho_bytes  | 1329       | 380       | 949                   | t-test pareado   | 0.0                      | —                 |


### 3.1 RQ1 — Tempo de Resposta

Em TODAS as consultas:

- GraphQL apresentou tempos **muito maiores** do que REST.
- Os testes de Wilcoxon retornaram **p < 0.0001**, indicando diferenças altamente significativas.
- O tamanho de efeito (d ≈ 0.76–0.87) indica efeito forte.

**Conclusão RQ1:**  
**REST é significativamente mais rápido do que GraphQL.**

### 3.2 RQ2 — Tamanho das Respostas

GraphQL retornou respostas **muito menores** nas consultas:

- simples  
- filtrada  
- composta  

Na consulta por ID, o tamanho foi idêntico.

Os testes t pareados indicaram significância (p = 0.0).

**Conclusão RQ2:**  
**GraphQL retorna mensagens significativamente menores, exceto na consulta por ID.**

---

## 4. Discussão

Os resultados permitem observar dois pontos principais:

### 4.1 Tempo de Resposta

GraphQL foi consistentemente mais lento.  
Isso pode ocorrer devido a:

- sobrecarga na interpretação e resolução dos schemas;  
- construção dinâmica de objetos;  
- fluxo interno mais complexo.

REST, por outro lado:

- executa rotas diretas;  
- responde com estruturas prontas;  
- apresenta menor latência.

**REST apresenta vantagem clara em termos de velocidade.**

### 4.2 Tamanho das Respostas

GraphQL retornou respostas menores porque:

- apenas os campos solicitados são enviados;  
- evita dados desnecessários;  
- otimiza o payload.

Isso resulta em economia de tráfego e maior eficiência em redes limitadas.

**GraphQL apresenta vantagem clara em termos de compactação.**

### 4.3 Síntese Final

- REST vence em **tempo de resposta**.  
- GraphQL vence em **tamanho das respostas**.  
- A escolha depende do cenário:  
  - baixo atraso → REST  
  - economia de dados → GraphQL  

---

## 5. Conclusão Geral

O experimento rejeitou parcialmente a hipótese alternativa (H1):

- **Não** houve melhor desempenho de tempo no GraphQL.  
- **Houve** melhor desempenho no tamanho das respostas.  

Portanto:

- **REST é mais rápido.**
- **GraphQL envia respostas menores.**

Esse estudo reforça que cada tecnologia possui vantagens específicas, e a escolha adequada depende das características da aplicação.

---

