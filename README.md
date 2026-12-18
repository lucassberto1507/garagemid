# GaragemID

Prontuário veicular verificável, transferência segura de posse, inteligência de custos, rede de oficinas e comunidade automotiva em uma aplicação web (`index.html`).

## Visão Geral

O **GaragemID** centraliza o histórico técnico e documental de veículos em uma linha do tempo auditável. Serviços e manutenções são vinculados a **Nota Fiscal** com extração automática de campos, conferência de placa e cronologia, prevenção de duplicidades e proteção de dados pessoais sob a **LGPD** na visualização pública.

## Principais Funcionalidades

- **Garagem & Comparativo:** cadastro de veículos com validação de placa duplicada, indicadores gerais (KPIs), comparativo rápido entre veículos (odômetro, NFs, custo por km e última NF) e consulta aberta de **Prontuário Único** por placa com foco técnico e tarja LGPD.
- **Prontuário Veicular & Linha do Tempo:** filtragem por tipo (`Todos`, `Serviços (NF)`, `Sinistros`, `Marco de KM`, `Transferências`), busca por palavra-chave, ordenação temporal ajustável (`maior para o menor` ou `menor para o maior`), impressão/exportação em PDF e **Retificação com Double Check** preservando o histórico anterior.
- **Documentos & Notas Fiscais (LGPD):** alternância entre visualização pública protegida por tarja e visualização original do proprietário, além de download da NF.
- **Transferência & Resgate de Posse:** geração de código de transferência (`GID-...`) e resgate de posse com atualização do histórico de proprietários, odômetro e registro na linha do tempo.
- **Saúde Preventiva & Custos:** cálculo de score mecânico estimado, custo histórico por km, projeção de 12 meses baseada na média mensal de rodagem, composição de gastos e plano preventivo por componente.
- **Oficinas Verificadas & Orçamentos:** busca, filtros por especialidade, marca e raio de distância (a partir de bairros predefinidos ou geolocalização do navegador), mapa de proximidade, cadastro de oficinas/serviços e fluxo de solicitação, aprovação e conversão de orçamento em serviço com NF.
- **Prazos & Checklist Pré-Viagem:** controle de vencimentos (licenciamento, seguro/proteção, garantias) e checklist interativo antes de pegar estrada.
- **Comunidade:** espaço para publicações, curtidas e comentários entre proprietários.

## Estrutura do Projeto

- `index.html`: aplicação completa (interface com Tailwind CSS e tema claro/escuro, regras de negócio e persistência no `localStorage`).
- `atualizar.py`: script de entrada que prepara e valida o `index.html` e aciona o fluxo de publicação.
- `publicar.py`: script de automação Git para adicionar alterações, realizar *commit* e enviar para o repositório remoto (`origin/main`).

## Como Executar Localmente

1. Acesse a pasta do projeto (ex.: `E:\Projetos\garagemid`).
2. Abra o arquivo `index.html` diretamente no navegador (ou sirva a pasta com um servidor local estático).
3. Para atualizar e publicar alterações no repositório Git, execute:

```bash
python atualizar.py
```

Após o *deploy* no GitHub Pages, utilize `Ctrl + Shift + R` (Windows/Linux) ou `Cmd + Shift + R` (Mac) no navegador para atualizar o cache caso necessário.

## Privacidade e Dados

Na versão atual, os dados da aplicação são armazenados localmente no navegador via `localStorage` (`garagemid_state_v3` e `garagemid_theme_mode`). A visualização pública de notas fiscais e prontuários aplica tarjas de ocultação a dados pessoais e identificadores sensíveis conforme a LGPD.