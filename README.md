# EliasDev — Gestão de Equipamentos Industriais

Sistema de gestão de equipamentos industriais desenvolvido por **José Elias Neto**,
aluno do curso de Análise e Desenvolvimento de Sistemas.

O projeto nasceu como um sistema de linha de comando (CLI) e evoluiu para um
**dashboard web interativo**, mantendo a mesma base de dados (JSON) entre as
duas versões.

## Visão geral

| Versão | Arquivo | Descrição |
|---|---|---|
| CLI | `projeto em python/trabalho projeto portifolio.py` | Sistema original em terminal: menu de comandos digitados (ADD, LIST, UPDATE, DELETE, STATS, SEARCH...). |
| Dashboard | `projeto em python/dashboard_eliasdev.py` | Painel web em Streamlit com gráficos, filtros, indicadores e formulários visuais. |

Ambas as versões leem e gravam no mesmo arquivo `projeto em python/equipamentos.json`,
podendo ser usadas de forma intercambiável.

## Funcionalidades

- **Cadastrar** equipamentos (nome e valor)
- **Listar** todos os equipamentos com valor total
- **Atualizar** nome, valor ou status de conclusão
- **Excluir** equipamentos
- **Buscar** equipamentos por nome
- **Estatísticas**: total de itens, valor total, concluídos vs. em andamento
- **Histórico**: cada alteração feita em um equipamento fica registrada
- Persistência de dados em **JSON**, com validação do formato ao carregar o arquivo

## Dashboard (EliasDev)

O dashboard adiciona uma camada visual e interativa sobre o sistema original:

- **Visão Geral**: indicadores (total de equipamentos, valor total, % concluído,
  valor médio) e gráficos — rosca de status, barras de valor por equipamento e
  ranking de equipamentos com mais alterações.
- **Equipamentos**: tabela com busca, filtro por status, ordenação, exportação
  em CSV e histórico detalhado por item.
- **Adicionar**: formulário de cadastro com validação.
- **Atualizar / Excluir**: edição de nome/valor/status e exclusão com confirmação,
  tudo registrado automaticamente no histórico.
- **Buscar**: busca em tempo real por nome.
- **Sobre**: informações sobre o projeto e o autor.

### Como executar o dashboard

```bash
cd "projeto em python"
pip install -r requirements.txt
streamlit run dashboard_eliasdev.py
```

O navegador abrirá automaticamente em `http://localhost:8501`.

### Como executar a versão CLI

```bash
cd "projeto em python"
python3 "trabalho projeto portifolio.py"
```

Digite `HELP` a qualquer momento para ver os comandos disponíveis.

## Estrutura de dados

Cada equipamento é armazenado como um objeto no arquivo `equipamentos.json`:

```json
{
    "nome": "capacete",
    "valor": 250.0,
    "conclusao": false,
    "historico": []
}
```

- `nome`: nome do equipamento
- `valor`: valor em reais (R$)
- `conclusao`: `true` se o equipamento está concluído, `false` se está em andamento
- `historico`: lista de textos com o registro de cada alteração feita no item

## Tecnologias utilizadas

- **Python 3**
- **Streamlit** — interface web do dashboard
- **Plotly** — gráficos interativos
- **Pandas** — manipulação tabular dos dados
- **JSON** — persistência de dados

## Outros arquivos do repositório

Além do sistema principal, a pasta `projeto em python/` contém pequenos
exercícios feitos durante o curso (`praticaaulas.py`, `exemplos de Função.py`,
`sistema de compras de mercado.py`) e um diário de bordo do uso de IA no
desenvolvimento do projeto (`projeto portifolio IA.md`).

## Autor

**José Elias Neto** — Análise e Desenvolvimento de Sistemas
