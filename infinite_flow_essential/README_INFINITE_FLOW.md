# Infinite Flow - Sistema de Controle Financeiro

## 📋 Descrição

O **Infinite Flow** é um sistema completo de controle financeiro desenvolvido em Flask que permite gerenciar receitas, despesas, investimentos, cartão de crédito, caixinhas de economia e reserva de emergência. O sistema inclui funcionalidades avançadas de categorização, recorrência e análise financeira.

## ✨ Funcionalidades Principais

### 🏦 Fluxo de Caixa
- **Receitas e Despesas**: Controle completo com categorização personalizada
- **Categorias Dinâmicas**: Sistema de categorias e subcategorias separadas por tipo
- **Filtros Avançados**: Filtros por período, categoria e tipo de lançamento
- **Relatórios**: Gráficos e análises do fluxo financeiro

### 📈 Investimentos
- **Carteiras Separadas**: Investimentos brasileiros e do exterior
- **Tickers Dinâmicos**: Categorização automática por tipo de carteira
- **Corretoras**: Sistema de corretoras pré-configuradas por tipo
- **Operações**: Registro de compra e venda com histórico completo

### 💳 Cartão de Crédito
- **Parcelamento**: Controle de parcelas com cálculo automático
- **Integração**: Lançamentos automáticos no histórico de despesas
- **Múltiplos Cartões**: Gerenciamento de vários cartões
- **Categorização**: Usa o mesmo sistema de categorias das despesas

### 🎯 Caixinhas (Savings Boxes)
- **Objetivos Personalizados**: Crie caixinhas para diferentes sonhos
- **Recorrência**: Programação de contribuições automáticas
- **Expectativa de Retorno**: Cálculo baseado no CDI
- **Progresso Visual**: Acompanhamento do progresso das metas

### 🛡️ Reserva de Emergência
- **Contribuições Recorrentes**: Sem data de término definida
- **Múltiplas Contas**: Diversificação em diferentes investimentos
- **Saques Automáticos**: Atualização automática do saldo
- **Dicas Financeiras**: Orientações sobre reserva de emergência

## 🚀 Como Executar

### Método 1: Usando o Launcher Python (Recomendado)

1. **Baixe o arquivo `infinite_flow_launcher.py`**
2. **Execute o comando:**
   ```bash
   python infinite_flow_launcher.py
   ```
3. **O launcher irá:**
   - Verificar e instalar dependências automaticamente
   - Configurar a estrutura do projeto
   - Iniciar a aplicação
   - Abrir o navegador automaticamente

### Método 2: Execução Manual

1. **Instale as dependências:**
   ```bash
   pip install flask flask-sqlalchemy flask-login werkzeug
   ```

2. **Navegue até o diretório do projeto:**
   ```bash
   cd infinite-flow-project/infinite-flow-final
   ```

3. **Execute a aplicação:**
   ```bash
   python run.py
   ```

4. **Acesse no navegador:**
   ```
   http://localhost:5011
   ```

## 🔐 Credenciais de Acesso

- **Usuário:** `admin`
- **Senha:** `admin123`

## 📁 Estrutura do Projeto

```
infinite-flow-project/
├── infinite-flow-final/
│   ├── src/
│   │   ├── app.py                 # Aplicação principal
│   │   ├── models.py              # Modelos do banco de dados
│   │   ├── auth/                  # Módulo de autenticação
│   │   ├── finance/               # Módulo financeiro
│   │   ├── management/            # Módulo de gerenciamento
│   │   ├── master/                # Módulo administrativo
│   │   ├── main/                  # Módulo principal
│   │   ├── static/                # Arquivos estáticos (CSS, JS)
│   │   └── templates/             # Templates HTML
│   └── run.py                     # Arquivo de execução
└── infinite_flow_launcher.py      # Launcher automático
```

## 🎨 Modais Personalizados

### Modal de Novo Lançamento
- Seleção dinâmica de tipo (Receita/Despesa/Investimento/etc.)
- Categorização automática baseada no tipo
- Campos adaptativos conforme o tipo selecionado

### Modal de Categorias
- Criação de novas categorias e subcategorias
- Separação por tipo (receita/despesa)
- Interface intuitiva para gerenciamento

### Modal de Investimentos
- Seleção de carteira (Brasileira/Exterior)
- Tickers filtrados por tipo de carteira
- Corretoras pré-configuradas por carteira
- Registro de operações de compra/venda

### Modal de Caixinhas
- **Aba "Adicionar Valor"**: Contribuição para caixinhas existentes
- **Aba "Nova Caixinha"**: Criação de novos objetivos
- **Aba "Minhas Caixinhas"**: Visualização e gerenciamento
- Sistema de cores e recorrência

### Modal de Cartão de Crédito
- Campo específico para número de parcelas
- Integração com categorias de despesas
- Múltiplos cartões configuráveis
- Cálculo automático de parcelas

### Modal de Reserva de Emergência
- Operações de adição e retirada
- Sistema de recorrência sem data limite
- Múltiplas contas/investimentos
- Dicas educativas sobre reserva

## 🛠️ Tecnologias Utilizadas

- **Backend:** Flask (Python)
- **Banco de Dados:** SQLite com SQLAlchemy
- **Frontend:** HTML5, CSS3, JavaScript
- **Autenticação:** Flask-Login
- **Interface:** Bootstrap 4 + Custom CSS

## 📊 Funcionalidades Avançadas

### Sistema de Categorização
- **Categorias Separadas**: Receitas e despesas têm categorias independentes
- **Subcategorias**: Sistema hierárquico de categorização
- **Criação Dinâmica**: Adicione novas categorias via interface

### Recorrência Inteligente
- **Caixinhas**: Contribuições programadas por período definido
- **Reserva**: Contribuições sem data de término
- **Flexibilidade**: Diária, semanal, quinzenal, mensal, etc.

### Integração Automática
- **Cartão → Despesas**: Lançamentos de cartão viram despesas automaticamente
- **Saques → Saldos**: Saques de caixinhas/reserva atualizam saldos
- **Categorização**: Sistema unificado entre módulos

### Análise Financeira
- **Gráficos**: Visualização do fluxo de caixa mensal
- **Relatórios**: Maiores despesas e análises por categoria
- **Projeções**: Expectativas de retorno para caixinhas

## 🔧 Configurações Avançadas

### Personalização de Corretoras
- **Brasileiras**: Rico, Clear, XP, BTG, Inter, etc.
- **Exterior**: Avenue, Passfolio, TD Ameritrade, etc.
- **Adição Dinâmica**: Crie novas corretoras conforme necessário

### Tipos de Conta para Reserva
- Poupança (Caixa, Itaú, etc.)
- Conta Corrente
- CDB
- Tesouro Direto
- Outros investimentos

### Expectativas de Retorno
- **CDI**: Base para cálculo de rendimento das caixinhas
- **Configurável**: Ajuste percentuais conforme estratégia
- **Projeções**: Visualize o crescimento esperado

## 📱 Interface Responsiva

O sistema foi desenvolvido com design responsivo, funcionando perfeitamente em:
- **Desktop**: Interface completa com todos os recursos
- **Tablet**: Layout adaptado para telas médias
- **Mobile**: Interface otimizada para smartphones

## 🔒 Segurança

- **Autenticação**: Sistema de login seguro
- **Sessões**: Gerenciamento de sessões de usuário
- **Validação**: Validação de dados no frontend e backend
- **Isolamento**: Dados separados por usuário

## 📈 Roadmap Futuro

- [ ] API REST para integração com apps móveis
- [ ] Importação de extratos bancários
- [ ] Notificações de vencimentos
- [ ] Relatórios em PDF
- [ ] Dashboard com métricas avançadas
- [ ] Integração com APIs de cotações
- [ ] Sistema de backup automático

## 🤝 Suporte

Para dúvidas, sugestões ou problemas:
1. Verifique se todas as dependências estão instaladas
2. Confirme que a porta 5011 está disponível
3. Execute o launcher com privilégios adequados
4. Consulte os logs de erro para diagnóstico

## 📄 Licença

Este projeto foi desenvolvido pela Manus AI para uso educacional e pessoal.

---

**Desenvolvido com ❤️ pela Manus AI**

