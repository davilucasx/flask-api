# 🐳 API de Funcionários com Flask e Docker

Este é um projeto desenvolvido para praticar a criação de uma API REST utilizando Flask e executá-la em um container Docker. A API realiza operações de CRUD (Criar, Listar, Atualizar e Remover) de funcionários.

## 🚀 Tecnologias Utilizadas

- Python 3
- Flask
- Docker

## 📋 Funcionalidades

- ✅ Listar todos os funcionários
- ✅ Buscar um funcionário por ID
- ✅ Cadastrar um novo funcionário
- ✅ Atualizar um funcionário
- ✅ Remover um funcionário

## 🛠️ Como rodar este projeto localmente

Antes de começar, é necessário ter o Docker instalado na sua máquina.

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/api-funcionarios.git
```

### 2. Entrar na pasta do projeto

```bash
cd api-funcionarios
```

### 3. Criar a imagem Docker

```bash
docker build -t api-funcionarios .
```

### 4. Executar o container

```bash
docker run -p 5000:5000 api-funcionarios
```


## 📌 Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/` | Verifica se a API está funcionando |
| GET | `/funcionarios` | Lista todos os funcionários |
| GET | `/funcionarios/{id}` | Busca um funcionário por ID |
| POST | `/funcionarios` | Cadastra um novo funcionário |
| PUT | `/funcionarios/{id}` | Atualiza um funcionário |
| DELETE | `/funcionarios/{id}` | Remove um funcionário |

## 📄 Exemplo de JSON

```json
{
  "nome": "Lucas Davi",
  "cargo": "Desenvolvedor",
  "salario": 3000
}
```
