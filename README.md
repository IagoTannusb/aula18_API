# Projeto Pokemon API - Padrões de Arquitetura e Contrato de Dados

Este projeto tem como objetivo demonstrar a implementação de uma API (ou script de coleta) utilizando o padrão **MVC (Model-View-Controller)** e o conceito de **Contratos de Dados (Data Contracts)**.

---

## Parte 1: Conceitos Fundamentais

### 1. O que é um Contrato de Dados (Data Contract)?
Um **Contrato de Dados** é um acordo formal entre quem fornece os dados e quem os consome. Ele define a estrutura, os tipos e as regras de validação que as informações devem seguir.

*   **Por que usar?** Garante que o sistema não "quebre" se uma API externa enviar um dado inesperado (ex: um texto onde deveria ser um número).
*   **Como aplicamos?** No Python, utilizamos a biblioteca **Pydantic**. Ela atua como um "filtro" ou "segurança" na entrada e saída dos dados.

### 2. O que é MVC (Model-View-Controller)?
O MVC é um padrão de arquitetura de software que separa a aplicação em três camadas de responsabilidade:

*   **Model (Modelo):** É a camada que fala com o banco de dados. Ela conhece as tabelas, as colunas e as regras de persistência.
*   **View (Visão):** É a interface com o usuário. Pode ser uma página web, um aplicativo mobile ou, neste caso, as mensagens que aparecem no seu terminal (CLI).
*   **Controller (Controlador):** É o "cérebro". Ele recebe as ordens da View, processa a lógica de negócio (como chamar uma API externa) e decide o que o Model deve salvar no banco.

### Exemplo Genérico de Aplicação (Fluxo de Cadastro):
1.  **View:** O usuário preenche um formulário de cadastro.
2.  **Controller:** Recebe os dados, valida se a senha é forte e se o e-mail é válido (usando o **Contrato de Dados**).
3.  **Model:** Se tudo estiver certo, o Controller manda o Model salvar o novo usuário no banco de dados.

---

## Parte 2: Aplicação Prática na Pasta `src`

Neste projeto, a estrutura da pasta `src` foi organizada para refletir exatamente essas responsabilidades:

### 📂 `src/schema.py` (O Contrato de Dados)
Define a classe `PokemonSchema` usando Pydantic.
*   **Papel:** Garante que todo Pokemon processado pela nossa lógica tenha obrigatoriamente um `name` (string) e um `type` (string). Se a PokeAPI mudar o formato, o erro será barrado aqui antes de chegar ao banco.

### 📂 `src/db.py` e `src/models.py` (O Model)
Configuram o SQLAlchemy e a estrutura da tabela.
*   **Papel:** O `db.py` cuida da conexão física com o arquivo `pokemon.db`. O `models.py` define a tabela `pokemons` com suas colunas (`id`, `name`, `type`, `created_at`). É a representação fiel do que existe no disco.

### 📂 `src/controller.py` (O Controller)
Contém as funções `fetch_pokemon_data` e `add_pokemon_to_db`.
*   **Papel:** Orquestra o fluxo. Ele chama a API externa, transforma o JSON bruto em um objeto validado pelo `schema.py` e depois chama o `models.py` para salvar no banco. Ele não sabe "como" o banco salva, ele apenas envia o comando.

### 📂 `src/main.py` (A View / Entry Point)
Contém o loop principal e os comandos de `print`.
*   **Papel:** É a interface que o usuário final vê. Ele inicia o processo, decide a frequência de coleta (time.sleep) e exibe as mensagens de sucesso ou erro no console.

---

## Como Executar
1. Instale as dependências (requests, sqlalchemy, pydantic).
2. Execute o comando: `python src/main.py`.
3. O banco de dados `pokemon.db` será criado automaticamente na raiz do projeto.
