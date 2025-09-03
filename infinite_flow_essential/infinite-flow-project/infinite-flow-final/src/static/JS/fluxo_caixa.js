/*
    ARQUIVO: fluxo_caixa.js
    -----------------------
    OBJETIVO:
    Controlar as interações da página de Fluxo de Caixa, incluindo:
    - Abertura de modais específicos para cada tipo de operação
    - Pré-seleção de tipos nos modais de receita/despesa
    - Gerenciamento de eventos dos botões '+' nos cards
    - Lógica para carregar e filtrar categorias/subcategorias
    - Lógica para adicionar novas categorias/subcategorias
    - Lógica para investimentos (corretoras, tipos)
    - Lógica para cartões de crédito (adicionar cartão, categorias)
    - Lógica para caixinhas (criar, adicionar valor, recorrência, expectativa de retorno)
    - Lógica para reserva de emergência (adicionar/retirar, recorrência)
*/

document.addEventListener('DOMContentLoaded', function() {
    const addTransactionModal = document.getElementById('addTransactionModal');
    const addCategoryModal = document.getElementById('addCategoryModal');
    const transactionForm = document.getElementById('transactionForm');
    const addCategoryForm = document.getElementById('addCategoryForm');
    const categoriaSelect = document.getElementById('categoria');
    const subcategoriaSelect = document.getElementById('subcategoria');
    const newCategoryTypeSelect = document.getElementById('newCategoryType');
    const newCategoryNameInput = document.getElementById('newCategoryName');
    const newSubCategoryNameInput = document.getElementById('newSubCategoryName');

    let allCategories = [];
    let allSubcategories = [];

    // Função para carregar categorias e subcategorias do backend
    async function loadCategories() {
        try {
            const response = await fetch('/finance/api/categorias');
            const data = await response.json();
            allCategories = data.categorias;
            allSubcategories = data.subcategorias;
        } catch (error) {
            console.error('Erro ao carregar categorias:', error);
        }
    }

    // Função para popular o select de categorias baseado no tipo (receita/despesa)
    function populateCategories(type, targetCategorySelect, targetSubcategorySelect) {
        targetCategorySelect.innerHTML = '<option value="" disabled selected>Selecione...</option>';
        const filteredCategories = allCategories.filter(cat => cat.tipo === type);
        filteredCategories.forEach(categoria => {
            const option = document.createElement('option');
            option.value = categoria.id;
            option.textContent = categoria.nome;
            targetCategorySelect.appendChild(option);
        });
        populateSubcategories(targetCategorySelect, targetSubcategorySelect); // Limpa subcategorias ao mudar a categoria principal
    }

    // Função para popular o select de subcategorias baseado na categoria selecionada
    function populateSubcategories(targetCategorySelect, targetSubcategorySelect) {
        targetSubcategorySelect.innerHTML = '<option value="" selected>Selecione...</option>';
        const selectedCategoryId = targetCategorySelect.value;
        if (selectedCategoryId) {
            const filteredSubcategories = allSubcategories.filter(sub => sub.categoria_id == selectedCategoryId);
            filteredSubcategories.forEach(subcategoria => {
                const option = document.createElement('option');
                option.value = subcategoria.id;
                option.textContent = subcategoria.nome;
                targetSubcategorySelect.appendChild(option);
            });
        }
    }

    // Event listener para o tipo de lançamento (receita/despesa) no modal principal
    if (addTransactionModal) {
        addTransactionModal.addEventListener('change', function(event) {
            if (event.target.name === 'tipo') {
                const selectedType = event.target.value;
                if (selectedType === 'receita' || selectedType === 'despesa') {
                    populateCategories(selectedType, categoriaSelect, subcategoriaSelect);
                } else {
                    categoriaSelect.innerHTML = '<option value="" disabled selected>Selecione...</option>';
                    subcategoriaSelect.innerHTML = '<option value="" selected>Selecione...</option>';
                }
            }
        });
    }

    // Event listener para a seleção de categoria no modal principal
    if (categoriaSelect) {
        categoriaSelect.addEventListener('change', () => populateSubcategories(categoriaSelect, subcategoriaSelect));
    }

    // Função para abrir o modal de novo lançamento com o tipo pré-selecionado (para receita e despesa)
    function openNewTransactionModal(type) {
        var modal = new bootstrap.Modal(addTransactionModal);
        var radioButtons = document.querySelectorAll('input[name="tipo"]');
        radioButtons.forEach(function(radio) {
            radio.checked = false;
        });
        var targetRadio = document.getElementById('tipo' + type.charAt(0).toUpperCase() + type.slice(1));
        if (targetRadio) {
            targetRadio.checked = true;
            populateCategories(type, categoriaSelect, subcategoriaSelect); // Popula categorias ao abrir o modal
        }
        modal.show();
    }

    // Função para abrir modais específicos para cada tipo de operação
    function openSpecificModal(modalId) {
        var modal = new bootstrap.Modal(document.getElementById(modalId));
        modal.show();
    }

    // Event listeners para os botões '+' dos cards de Receita e Despesa (usam o modal padrão)
    var btnAddReceita = document.getElementById('btnAddReceita');
    if (btnAddReceita) {
        btnAddReceita.addEventListener('click', function(e) {
            e.stopPropagation(); // Evita que o clique no botão acione o clique no card
            openNewTransactionModal('receita');
        });
    }

    var btnAddDespesa = document.getElementById('btnAddDespesa');
    if (btnAddDespesa) {
        btnAddDespesa.addEventListener('click', function(e) {
            e.stopPropagation(); // Evita que o clique no botão acione o clique no card
            openNewTransactionModal('despesa');
        });
    }

    // Event listeners para os botões '+' dos novos cards (usam modais específicos)
    var btnAddInvestimento = document.getElementById('btnAddInvestimento');
    if (btnAddInvestimento) {
        btnAddInvestimento.addEventListener('click', function(e) {
            e.stopPropagation();
            openSpecificModal('modalInvestimento');
        });
    }

    var btnAddCartao = document.getElementById('btnAddCartao');
    if (btnAddCartao) {
        btnAddCartao.addEventListener('click', function(e) {
            e.stopPropagation();
            openSpecificModal('modalCartao');
        });
    }

    var btnAddCaixinha = document.getElementById('btnAddCaixinha');
    if (btnAddCaixinha) {
        btnAddCaixinha.addEventListener('click', function(e) {
            e.stopPropagation();
            openSpecificModal('modalCaixinha');
        });
    }

    var btnAddReserva = document.getElementById('btnAddReserva');
    if (btnAddReserva) {
        btnAddReserva.addEventListener('click', function(e) {
            e.stopPropagation();
            openSpecificModal('modalReserva');
        });
    }

    // Event listener para o card de Receitas (mantido para compatibilidade)
    var cardReceitas = document.getElementById('cardReceitas');
    if (cardReceitas) {
        cardReceitas.addEventListener('click', function() {
            openNewTransactionModal('receita');
        });
    }

    // Event listener para o card de Despesas (mantido para compatibilidade)
    var cardDespesas = document.getElementById('cardDespesas');
    if (cardDespesas) {
        cardDespesas.addEventListener('click', function() {
            openNewTransactionModal('despesa');
        });
    }

    // Event listener para o botão 'Novo Lançamento'
    var btnNovoLancamento = document.querySelector('[data-bs-target="#addTransactionModal"]');
    if (btnNovoLancamento) {
        btnNovoLancamento.addEventListener('click', function() {
            // Seleciona 'receita' como padrão
            var receitaRadio = document.getElementById('tipoReceita');
            if (receitaRadio) {
                receitaRadio.checked = true;
                populateCategories('receita', categoriaSelect, subcategoriaSelect);
            }
        });
    }

    // Submissão do formulário de adicionar categoria/subcategoria
    if (addCategoryForm) {
        addCategoryForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            const tipo = newCategoryTypeSelect.value;
            const nome_categoria = newCategoryNameInput.value;
            const nome_subcategoria = newSubCategoryNameInput.value;

            try {
                const response = await fetch('/finance/api/add_category', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ tipo, nome_categoria, nome_subcategoria })
                });
                const result = await response.json();
                if (result.success) {
                    alert(result.message);
                    await loadCategories(); // Recarrega as categorias após adicionar
                    // Atualiza o select de categorias no modal de transação
                    const currentTransactionType = document.querySelector('input[name="tipo"]:checked');
                    if (currentTransactionType) {
                        populateCategories(currentTransactionType.value, categoriaSelect, subcategoriaSelect);
                    }
                    addCategoryModal.querySelector('.btn-close').click(); // Fecha o modal
                    addCategoryForm.reset(); // Limpa o formulário
                } else {
                    alert('Erro: ' + result.message);
                }
            } catch (error) {
                console.error('Erro ao adicionar categoria:', error);
                alert('Erro ao adicionar categoria. Verifique o console para mais detalhes.');
            }
        });
    }

    // Função para carregar dados do fluxo de caixa via API
    function carregarDadosFluxoCaixa() {
        fetch('/finance/api/fluxo-caixa-dados')
            .then(response => response.json())
            .then(data => {
                // Aqui você pode processar os dados e atualizar a tabela
                console.log('Dados do fluxo de caixa:', data);
            })
            .catch(error => {
                console.error('Erro ao carregar dados:', error);
            });
    }

    // Carregar dados iniciais
    loadCategories();
    carregarDadosFluxoCaixa();


    // Lógica para Investimentos
    const investimentoTipoSelect = document.getElementById("investimentoTipo");
    const investimentoCorretoraSelect = document.getElementById("investimentoCorretora");
    const addCorretoraForm = document.getElementById("addCorretoraForm");
    const newCorretoraTypeSelect = document.getElementById("newCorretoraType");
    const newCorretoraNameInput = document.getElementById("newCorretoraName");
    const investimentoForm = document.getElementById("investimentoForm");

    let allCorretoras = [];

    // Função para carregar corretoras do backend
    async function loadCorretoras() {
        try {
            const response = await fetch("/finance/api/corretoras");
            const data = await response.json();
            allCorretoras = data.corretoras;
        } catch (error) {
            console.error("Erro ao carregar corretoras:", error);
        }
    }

    // Função para popular o select de corretoras baseado no tipo (brasileira/exterior)
    function populateCorretoras(type) {
        investimentoCorretoraSelect.innerHTML = '<option value="" disabled selected>Selecione...</option>';
        const filteredCorretoras = allCorretoras.filter(corr => corr.tipo === type);
        filteredCorretoras.forEach(corretora => {
            const option = document.createElement("option");
            option.value = corretora.id;
            option.textContent = corretora.nome;
            investimentoCorretoraSelect.appendChild(option);
        });
    }

    // Event listener para o tipo de investimento (brasileira/exterior)
    if (investimentoTipoSelect) {
        investimentoTipoSelect.addEventListener("change", function() {
            populateCorretoras(this.value);
        });
    }

    // Submissão do formulário de adicionar corretora
    if (addCorretoraForm) {
        addCorretoraForm.addEventListener("submit", async function(e) {
            e.preventDefault();
            const tipo = newCorretoraTypeSelect.value;
            const nome = newCorretoraNameInput.value;

            try {
                const response = await fetch("/finance/api/corretoras", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({ tipo, nome })
                });
                const result = await response.json();
                if (result.success) {
                    alert(result.message);
                    await loadCorretoras(); // Recarrega as corretoras após adicionar
                    // Atualiza o select de corretoras no modal de investimento
                    const currentInvestimentoType = investimentoTipoSelect.value;
                    if (currentInvestimentoType) {
                        populateCorretoras(currentInvestimentoType);
                    }
                    document.getElementById("addCorretoraModal").querySelector(".btn-close").click(); // Fecha o modal
                    addCorretoraForm.reset(); // Limpa o formulário
                } else {
                    alert("Erro: " + result.message);
                }
            } catch (error) {
                console.error("Erro ao adicionar corretora:", error);
                alert("Erro ao adicionar corretora. Verifique o console para mais detalhes.");
            }
        });
    }

    // Submissão do formulário de investimento
    if (investimentoForm) {
        investimentoForm.addEventListener("submit", async function(e) {
            e.preventDefault();
            const formData = new FormData(investimentoForm);
            const data = Object.fromEntries(formData.entries());

            try {
                const response = await fetch("/finance/api/add_investimento", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                if (result.success) {
                    alert(result.message);
                    document.getElementById("modalInvestimento").querySelector(".btn-close").click(); // Fecha o modal
                    investimentoForm.reset(); // Limpa o formulário
                    // Recarregar dados do fluxo de caixa ou atualizar a interface se necessário
                } else {
                    alert("Erro: " + result.message);
                }
            } catch (error) {
                console.error("Erro ao adicionar investimento:", error);
                alert("Erro ao adicionar investimento. Verifique o console para mais detalhes.");
            }
        });
    }

    // Carregar corretoras iniciais
    loadCorretoras();


    // Lógica para Cartão de Crédito
    const cartaoSelect = document.getElementById("cartao_id");
    const categoriaCartaoSelect = document.getElementById("categoria_id_cartao");
    const subcategoriaCartaoSelect = document.getElementById("subcategoria_id_cartao");
    const formCartao = document.getElementById("formCartao");

    // Função para carregar cartões do backend
    async function loadCartoes() {
        try {
            const response = await fetch("/finance/api/cartoes");
            const data = await response.json();
            cartaoSelect.innerHTML = '<option value="" disabled selected>Selecione...</option>';
            data.cartoes.forEach(cartao => {
                const option = document.createElement("option");
                option.value = cartao.id;
                option.textContent = cartao.nome;
                cartaoSelect.appendChild(option);
            });
        } catch (error) {
            console.error("Erro ao carregar cartões:", error);
        }
    }

    // Função para popular o select de categorias para o modal de cartão (apenas despesas)
    function populateCategoriesCartao() {
        categoriaCartaoSelect.innerHTML = '<option value="" disabled selected>Selecione...</option>';
        const filteredCategories = allCategories.filter(cat => cat.tipo === "despesa");
        filteredCategories.forEach(categoria => {
            const option = document.createElement("option");
            option.value = categoria.id;
            option.textContent = categoria.nome;
            categoriaCartaoSelect.appendChild(option);
        });
        populateSubcategories(categoriaCartaoSelect, subcategoriaCartaoSelect);
    }

    // Event listener para a seleção de categoria no modal de cartão
    if (categoriaCartaoSelect) {
        categoriaCartaoSelect.addEventListener("change", () => populateSubcategories(categoriaCartaoSelect, subcategoriaCartaoSelect));
    }

    // Event listener para o botão "Adicionar novo cartão"
    const adicionarCartaoLink = document.getElementById("adicionarCartao");
    if (adicionarCartaoLink) {
        adicionarCartaoLink.addEventListener("click", async function(e) {
            e.preventDefault();
            const nomeCartao = prompt("Digite o nome do novo cartão:");
            const limiteCartao = prompt("Digite o limite do novo cartão:");

            if (nomeCartao && limiteCartao) {
                try {
                    const response = await fetch("/finance/api/cartoes", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json"
                        },
                        body: JSON.stringify({ nome: nomeCartao, limite: parseFloat(limiteCartao) })
                    });
                    const data = await response.json();
                    if (data.success) {
                        alert(data.message);
                        loadCartoes(); // Recarrega a lista de cartões
                    } else {
                        alert("Erro ao adicionar cartão: " + data.error);
                    }
                } catch (error) {
                    console.error("Erro ao adicionar cartão:", error);
                    alert("Erro ao adicionar cartão. Verifique o console para mais detalhes.");
                }
            }
        });
    }

    // Submissão do formulário de cartão
    if (formCartao) {
        formCartao.addEventListener("submit", async function(e) {
            e.preventDefault();
            const formData = new FormData(formCartao);
            const data = Object.fromEntries(formData.entries());

            try {
                const response = await fetch(formCartao.action, {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                if (result.success) {
                    alert(result.message);
                    document.getElementById("modalCartao").querySelector(".btn-close").click(); // Fecha o modal
                    formCartao.reset(); // Limpa o formulário
                    // Recarregar dados do fluxo de caixa ou atualizar a interface se necessário
                } else {
                    alert("Erro: " + result.message);
                }
            } catch (error) {
                console.error("Erro ao adicionar compra de cartão:", error);
                alert("Erro ao adicionar compra de cartão. Verifique o console para mais detalhes.");
            }
        });
    }

    // Carregar cartões e categorias/subcategorias para o modal de cartão quando ele for aberto
    const modalCartao = document.getElementById('modalCartao');
    if (modalCartao) {
        modalCartao.addEventListener("show.bs.modal", function (event) {
            loadCartoes();
            populateCategoriesCartao();
        });
    }


    // Lógica para Caixinhas
    const formNovaCaixinha = document.getElementById("formNovaCaixinha");
    const formAdicionarCaixinha = document.getElementById("formAdicionarCaixinha");
    const caixinhaExistenteSelect = document.getElementById("caixinha_existente");

    let allCaixinhas = [];

    // Função para carregar caixinhas do backend
    async function loadCaixinhas() {
        try {
            const response = await fetch("/finance/api/caixinhas");
            const data = await response.json();
            allCaixinhas = data.caixinhas;
            populateCaixinhasSelect();
        } catch (error) {
            console.error("Erro ao carregar caixinhas:", error);
        }
    }

    // Função para popular o select de caixinhas existentes
    function populateCaixinhasSelect() {
        caixinhaExistenteSelect.innerHTML = '<option value="" disabled selected>Selecione...</option>';
        allCaixinhas.forEach(caixinha => {
            const option = document.createElement("option");
            option.value = caixinha.id;
            const progresso = ((caixinha.valor_atual / caixinha.meta_valor) * 100).toFixed(1);
            option.textContent = `${caixinha.nome} (R$ ${caixinha.valor_atual.toFixed(2)} / R$ ${caixinha.meta_valor.toFixed(2)} - ${progresso}%)`;
            caixinhaExistenteSelect.appendChild(option);
        });
    }

    // Submissão do formulário de nova caixinha
    if (formNovaCaixinha) {
        formNovaCaixinha.addEventListener("submit", async function(e) {
            e.preventDefault();
            const formData = new FormData(formNovaCaixinha);
            const data = Object.fromEntries(formData.entries());

            try {
                const response = await fetch("/finance/api/add_caixinha", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                if (result.success) {
                    alert(result.message);
                    await loadCaixinhas(); // Recarrega as caixinhas após adicionar
                    formNovaCaixinha.reset(); // Limpa o formulário
                } else {
                    alert("Erro: " + result.message);
                }
            } catch (error) {
                console.error("Erro ao criar caixinha:", error);
                alert("Erro ao criar caixinha. Verifique o console para mais detalhes.");
            }
        });
    }

    // Submissão do formulário de adicionar valor à caixinha
    if (formAdicionarCaixinha) {
        formAdicionarCaixinha.addEventListener("submit", async function(e) {
            e.preventDefault();
            const formData = new FormData(formAdicionarCaixinha);
            const data = Object.fromEntries(formData.entries());

            try {
                const response = await fetch("/finance/api/add_valor_caixinha", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                if (result.success) {
                    alert(result.message);
                    await loadCaixinhas(); // Recarrega as caixinhas após adicionar valor
                    formAdicionarCaixinha.reset(); // Limpa o formulário
                    document.getElementById("modalCaixinha").querySelector(".btn-close").click(); // Fecha o modal
                } else {
                    alert("Erro: " + result.message);
                }
            } catch (error) {
                console.error("Erro ao adicionar valor à caixinha:", error);
                alert("Erro ao adicionar valor à caixinha. Verifique o console para mais detalhes.");
            }
        });
    }

    // Carregar caixinhas iniciais
    loadCaixinhas();


    // Lógica para Reserva de Emergência
    const formReserva = document.getElementById("formReserva");
    const saldoAtualReservaElement = document.getElementById("saldoAtualReserva");

    // Função para carregar saldo da reserva do backend
    async function loadReservaSaldo() {
        try {
            const response = await fetch("/finance/api/reserva-saldo");
            const data = await response.json();
            if (saldoAtualReservaElement) {
                saldoAtualReservaElement.textContent = `R$ ${data.saldo.toFixed(2)}`;
            }
        } catch (error) {
            console.error("Erro ao carregar saldo da reserva:", error);
        }
    }

    // Submissão do formulário de reserva
    if (formReserva) {
        formReserva.addEventListener("submit", async function(e) {
            e.preventDefault();
            const formData = new FormData(formReserva);
            const data = Object.fromEntries(formData.entries());

            try {
                const response = await fetch("/finance/api/add_reserva", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                if (result.success) {
                    alert(result.message);
                    document.getElementById("modalReserva").querySelector(".btn-close").click(); // Fecha o modal
                    formReserva.reset(); // Limpa o formulário
                    // Recarregar saldo da reserva
                    loadReservaSaldo();
                } else {
                    alert("Erro: " + result.message);
                }
            } catch (error) {
                console.error("Erro ao adicionar/retirar da reserva:", error);
                alert("Erro ao adicionar/retirar da reserva. Verifique o console para mais detalhes.");
            }
        });
    }

    // Carregar saldo da reserva inicial
    loadReservaSaldo();
});


