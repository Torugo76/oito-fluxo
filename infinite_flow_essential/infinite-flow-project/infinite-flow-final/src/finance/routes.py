from flask import render_template, redirect, url_for, flash, request, jsonify, current_app
from flask_login import login_required, current_user
from datetime import datetime

from . import finance_bp

@finance_bp.route("/fluxo-caixa")
@login_required
def fluxo_caixa():
    from src.models import Categoria, SubCategoria
    categorias = Categoria.query.filter_by(user_id=current_user.id).all()
    subcategorias = SubCategoria.query.filter_by(user_id=current_user.id).all()
    return render_template("finance/fluxo_caixa.html", categorias=categorias, subcategorias=subcategorias)

@finance_bp.route("/cartao-credito", methods=["GET", "POST"])
@login_required
def cartao_credito():
    from models import db, CartaoCredito, CompraCartao, FluxoCaixa, Categoria
    if request.method == "POST":
        try:
            compra = CompraCartao(
                descricao=request.form["descricao"],
                valor_total=float(request.form["valor_total"]),
                parcelas=int(request.form["parcelas"]),
                data_compra=datetime.strptime(request.form["data_compra"], "%Y-%m-%d").date(),
                cartao_id=int(request.form["cartao_id"]),
                categoria_id=int(request.form["categoria_id"]),
                subcategoria_id=request.form.get("subcategoria_id"),
                user_id=current_user.id
            )
            db.session.add(compra)
            db.session.flush()

            valor_parcela = compra.valor_total / compra.parcelas
            for i in range(compra.parcelas):
                mes_parcela = compra.data_compra.month + i
                ano_parcela = compra.data_compra.year
                if mes_parcela > 12:
                    ano_parcela += (mes_parcela - 1) // 12
                    mes_parcela = ((mes_parcela - 1) % 12) + 1
                data_parcela = compra.data_compra.replace(year=ano_parcela, month=mes_parcela, day=1)

                lancamento = FluxoCaixa(
                    descricao=f"{compra.descricao} ({i+1}/{compra.parcelas})",
                    valor=valor_parcela, tipo="despesa", data=data_parcela,
                    banco=compra.cartao.nome, user_id=current_user.id,
                    categoria_id=compra.categoria_id, subcategoria_id=compra.subcategoria_id, is_cartao=True,
                    compra_cartao_id=compra.id
                )
                db.session.add(lancamento)

            db.session.commit()
            flash(f"Compra {compra.descricao} registada com sucesso!", "success")
            return jsonify({"success": True, "message": "Compra registrada com sucesso!"}), 200
        except Exception as e:
            db.session.rollback()
            flash(f"Erro ao registar compra: {str(e)}", "danger")
            return jsonify({"success": False, "message": str(e)}), 500

@finance_bp.route("/fluxo-caixa/novo", methods=["POST"])
@login_required
def novo_lancamento():
    from models import db, Categoria, FluxoCaixa
    try:
        descricao = request.form["descricao"]
        valor = float(request.form["valor"])
        tipo = request.form["tipo"]
        data = datetime.strptime(request.form["data"], "%Y-%m-%d").date()
        categoria_id = request.form.get("categoria_id")
        subcategoria_id = request.form.get("subcategoria_id")
        banco = request.form.get("banco")

        if categoria_id:
            categoria = Categoria.query.get(categoria_id)
            if not categoria or categoria.user_id != current_user.id:
                flash("Categoria inválida.", "danger")
                return redirect(url_for("finance.fluxo_caixa"))
        else:
            categoria = None

        novo = FluxoCaixa(
            descricao=descricao,
            valor=valor,
            tipo=tipo,
            data=data,
            categoria_id=categoria_id,
            subcategoria_id=subcategoria_id,
            banco=banco,
            user_id=current_user.id
        )
        db.session.add(novo)
        db.session.commit()
        flash("Lançamento adicionado com sucesso!", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Erro ao adicionar lançamento: {str(e)}", "danger")
    return redirect(url_for("finance.fluxo_caixa"))

@finance_bp.route("/fluxo-caixa/editar/<int:lancamento_id>", methods=["GET", "POST"])
@login_required
def editar_lancamento(lancamento_id):
    from models import db, Categoria, FluxoCaixa
    lancamento = FluxoCaixa.query.get_or_404(lancamento_id)
    if lancamento.user_id != current_user.id:
        flash("Você não tem permissão para editar este lançamento.", "danger")
        return redirect(url_for("finance.fluxo_caixa"))

    if request.method == "POST":
        try:
            lancamento.descricao = request.form["descricao"]
            lancamento.valor = float(request.form["valor"])
            lancamento.tipo = request.form["tipo"]
            lancamento.data = datetime.strptime(request.form["data"], "%Y-%m-%d").date()
            lancamento.categoria_id = request.form.get("categoria_id")
            lancamento.subcategoria_id = request.form.get("subcategoria_id")
            lancamento.banco = request.form.get("banco")

            if lancamento.categoria_id:
                categoria = Categoria.query.get(lancamento.categoria_id)
                if not categoria or categoria.user_id != current_user.id:
                    flash("Categoria inválida.", "danger")
                    return redirect(url_for("finance.fluxo_caixa"))

            db.session.commit()
            flash("Lançamento atualizado com sucesso!", "success")
        except Exception as e:
            db.session.rollback()
            flash(f"Erro ao atualizar lançamento: {str(e)}", "danger")
        return redirect(url_for("finance.fluxo_caixa"))

    categorias = Categoria.query.filter_by(user_id=current_user.id).all()
    return render_template("finance/editar_lancamento.html", lancamento=lancamento, categorias=categorias)

@finance_bp.route("/fluxo-caixa/excluir/<int:lancamento_id>", methods=["POST"])
@login_required
def excluir_lancamento(lancamento_id):
    from models import db, FluxoCaixa
    lancamento = FluxoCaixa.query.get_or_404(lancamento_id)
    if lancamento.user_id != current_user.id:
        flash("Você não tem permissão para excluir este lançamento.", "danger")
        return redirect(url_for("finance.fluxo_caixa"))

    try:
        db.session.delete(lancamento)
        db.session.commit()
        flash("Lançamento excluído com sucesso!", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Erro ao excluir lançamento: {str(e)}", "danger")
    return redirect(url_for("finance.fluxo_caixa"))

@finance_bp.route("/api/fluxo-caixa-dados")
@login_required
def api_fluxo_caixa_dados():
    from models import FluxoCaixa
    lancamentos = FluxoCaixa.query.filter_by(user_id=current_user.id).order_by(FluxoCaixa.data.desc()).all()
    dados = []
    for l in lancamentos:
        dados.append({
            "id": l.id,
            "descricao": l.descricao,
            "valor": l.valor,
            "tipo": l.tipo,
            "data": l.data.strftime("%Y-%m-%d"),
            "categoria": l.categoria.nome if l.categoria else "N/A",
            "subcategoria": l.subcategoria.nome if l.subcategoria else "N/A",
            "banco": l.banco if l.banco else "N/A"
        })
    return jsonify(dados)

@finance_bp.route("/investimentos", methods=["GET", "POST"])
@login_required
def investimentos():
    from models import db, Investimento
    if request.method == "POST":
        try:
            novo_investimento = Investimento(
                ticker=request.form["ticker"].upper(),
                nome=request.form.get("nome"),
                quantidade=float(request.form["quantidade"]),
                preco_medio=float(request.form["preco_medio"]),
                tipo_operacao=request.form["tipo_operacao"],
                data_operacao=datetime.strptime(request.form["data_operacao"], "%Y-%m-%d").date(),
                corretora_id=request.form.get("corretora_id"),
                tipo=request.form.get("tipo"),
                user_id=current_user.id
            )
            db.session.add(novo_investimento)
            db.session.commit()
            flash("Operação de investimento registada com sucesso!", "success")
            return redirect(url_for("finance.investimentos"))
        except Exception as e:
            db.session.rollback()
            flash(f"Erro ao registar operação: {str(e)}", "danger")

    investimentos_user = Investimento.query.filter_by(user_id=current_user.id).order_by(Investimento.data_operacao.desc()).all()
    return render_template("finance/investimentos.html", investimentos=investimentos_user)

@finance_bp.route("/api/cartoes", methods=["GET", "POST"])
@login_required
def api_cartoes():
    from models import db, CartaoCredito
    if request.method == "POST":
        try:
            data = request.get_json()
            novo_cartao = CartaoCredito(
                nome=data["nome"],
                limite=float(data["limite"]),
                user_id=current_user.id
            )
            db.session.add(novo_cartao)
            db.session.commit()
            return jsonify({"success": True, "message": "Cartão criado com sucesso!"}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"success": False, "error": str(e)}), 500
    else:
        cartoes = CartaoCredito.query.filter_by(user_id=current_user.id).all()
        cartoes_data = []
        for c in cartoes:
            cartoes_data.append({"id": c.id, "nome": c.nome, "limite": c.limite})
        return jsonify({"cartoes": cartoes_data})

@finance_bp.route("/api/add_caixinha", methods=["POST"])
@login_required
def api_add_caixinha():
    from models import db, Caixinha
    data = request.get_json()
    nome = data.get("nome_caixinha")
    meta_valor = float(data.get("meta_valor", 0))
    data_meta = datetime.strptime(data.get("data_meta"), "%Y-%m-%d").date() if data.get("data_meta") else None
    cor = data.get("cor", "info")
    descricao = data.get("descricao_meta")
    recorrencia = data.get("recorrencia")
    expectativa_retorno = float(data.get("expectativa_retorno", 0)) if data.get("expectativa_retorno") else None

    try:
        nova = Caixinha(
            nome=nome,
            meta_valor=meta_valor,
            data_meta=data_meta,
            cor=cor,
            descricao=descricao,
            recorrencia=recorrencia,
            expectativa_retorno=expectativa_retorno,
            user_id=current_user.id
        )
        db.session.add(nova)
        db.session.commit()
        return jsonify({"success": True, "message": f"Caixinha \'{nova.nome}\' criada com sucesso!"}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500

@finance_bp.route("/api/add_valor_caixinha", methods=["POST"])
@login_required
def api_add_valor_caixinha():
    from models import db, Caixinha, FluxoCaixa
    data = request.get_json()
    caixinha_id = data.get("caixinha_id")
    valor = float(data.get("valor"))
    descricao = data.get("descricao", f"Adição à caixinha")
    data_lancamento = datetime.strptime(data.get("data"), "%Y-%m-%d").date()

    try:
        caixinha = Caixinha.query.get(caixinha_id)
        if not caixinha or caixinha.user_id != current_user.id:
            return jsonify({"success": False, "message": "Caixinha inválida."}), 400

        if valor < 0:
            caixinha.valor_atual += valor # Subtrai o valor para saque
        else:
            caixinha.valor_atual += valor # Adiciona o valor para depósito

        lancamento = FluxoCaixa(
            descricao=descricao,
            valor=valor,
            tipo="caixinha",
            data=data_lancamento,
            user_id=current_user.id,
            caixinha_id=caixinha_id
        )
        db.session.add(lancamento)
        db.session.commit()
        return jsonify({"success": True, "message": "Valor adicionado à caixinha com sucesso!"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500

@finance_bp.route("/api/add_reserva", methods=["POST"])
@login_required
def api_add_reserva():
    from models import db, FluxoCaixa
    data = request.get_json()
    operacao = data.get("operacao_reserva")
    valor = float(data.get("valor"))
    descricao = data.get("descricao")
    data_lancamento = datetime.strptime(data.get("data"), "%Y-%m-%d").date()
    banco = data.get("banco")
    recorrencia = data.get("recorrencia")

    try:
        tipo_lancamento = "reserva_entrada" if operacao == "adicionar" else "reserva_saida"

        lancamento = FluxoCaixa(
            descricao=descricao,
            valor=valor,
            tipo=tipo_lancamento,
            data=data_lancamento,
            banco=banco,
            user_id=current_user.id,
            recorrencia=recorrencia
        )
        db.session.add(lancamento)
        db.session.commit()

        acao = "adicionado à" if operacao == "adicionar" else "retirado da"
        return jsonify({"success": True, "message": f"Valor {acao} reserva de emergência com sucesso!"}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500

@finance_bp.route("/api/caixinhas")
@login_required
def api_caixinhas():
    from models import Caixinha
    caixinhas = Caixinha.query.filter_by(user_id=current_user.id).all()
    dados = []
    for c in caixinhas:
        dados.append({
            "id": c.id,
            "nome": c.nome,
            "valor_atual": c.valor_atual,
            "meta_valor": c.meta_valor,
            "progresso": (c.valor_atual / c.meta_valor * 100) if c.meta_valor > 0 else 0,
            "cor": c.cor,
            "descricao": c.descricao,
            "recorrencia": c.recorrencia,
            "expectativa_retorno": c.expectativa_retorno
        })
    return jsonify(dados)

@finance_bp.route("/api/reserva-saldo")
@login_required
def api_reserva_saldo():
    from models import FluxoCaixa
    entradas = FluxoCaixa.query.filter_by(user_id=current_user.id, tipo="reserva_entrada").all()
    saidas = FluxoCaixa.query.filter_by(user_id=current_user.id, tipo="reserva_saida").all()
    
    total_entradas = sum(l.valor for l in entradas)
    total_saidas = sum(l.valor for l in saidas)
    saldo = total_entradas - total_saidas
    
    return jsonify({
        "saldo": saldo,
        "total_entradas": total_entradas,
        "total_saidas": total_saidas
    })

@finance_bp.route("/api/categorias")
@login_required
def api_categorias():
    from src.models import Categoria, SubCategoria
    categorias = Categoria.query.filter_by(user_id=current_user.id).all()
    subcategorias = SubCategoria.query.filter_by(user_id=current_user.id).all()

    categorias_data = []
    for c in categorias:
        categorias_data.append({
            "id": c.id,
            "nome": c.nome,
            "tipo": c.tipo,
            "cor": c.cor
        })

    subcategorias_data = []
    for s in subcategorias:
        subcategorias_data.append({
            "id": s.id,
            "nome": s.nome,
            "categoria_id": s.categoria_id
        })
    return jsonify({"categorias": categorias_data, "subcategorias": subcategorias_data})

@finance_bp.route("/api/add_category", methods=["POST"])
@login_required
def api_add_category():
    from models import db, Categoria, SubCategoria
    data = request.get_json()
    tipo = data.get("tipo")
    nome_categoria = data.get("nome_categoria")
    nome_subcategoria = data.get("nome_subcategoria")

    try:
        if nome_categoria and not nome_subcategoria:
            nova_categoria = Categoria(
                nome=nome_categoria,
                tipo=tipo,
                user_id=current_user.id
            )
            db.session.add(nova_categoria)
            db.session.commit()
            return jsonify({"success": True, "message": "Categoria adicionada com sucesso!"}), 201
        elif nome_categoria and nome_subcategoria:
            categoria_existente = Categoria.query.filter_by(nome=nome_categoria, user_id=current_user.id).first()
            if not categoria_existente:
                categoria_existente = Categoria(
                    nome=nome_categoria,
                    tipo=tipo,
                    user_id=current_user.id
                )
                db.session.add(categoria_existente)
                db.session.flush()

            nova_subcategoria = SubCategoria(
                nome=nome_subcategoria,
                categoria_id=categoria_existente.id,
                user_id=current_user.id
            )
            db.session.add(nova_subcategoria)
            db.session.commit()
            return jsonify({"success": True, "message": "Subcategoria adicionada com sucesso!"}), 201
        else:
            return jsonify({"success": False, "message": "Dados inválidos para adicionar categoria/subcategoria."}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500

@finance_bp.route("/api/corretoras", methods=["GET", "POST"])
@login_required
def api_corretoras():
    from models import db, Corretora
    if request.method == "POST":
        try:
            data = request.get_json()
            nome = data.get("nome")
            tipo = data.get("tipo")

            nova_corretora = Corretora(
                nome=nome,
                tipo=tipo,
                user_id=current_user.id
            )
            db.session.add(nova_corretora)
            db.session.commit()
            return jsonify({"success": True, "message": "Corretora adicionada com sucesso!"}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({"success": False, "message": str(e)}), 500
    else:
        corretoras = Corretora.query.filter_by(user_id=current_user.id).all()
        corretoras_data = []
        for c in corretoras:
            corretoras_data.append({
                "id": c.id,
                "nome": c.nome,
                "tipo": c.tipo
            })
        return jsonify({"corretoras": corretoras_data})

@finance_bp.route("/api/add_investimento", methods=["POST"])
@login_required
def api_add_investimento():
    from models import db, Investimento
    data = request.get_json()
    ticker = data.get("ticker").upper()
    nome = data.get("nome")
    quantidade = float(data.get("quantidade"))
    preco_medio = float(data.get("valor"))
    tipo_operacao = data.get("tipo_operacao")
    data_operacao = datetime.strptime(data.get("data"), "%Y-%m-%d").date()
    corretora_id = data.get("corretora_id")
    tipo = data.get("tipo")

    try:
        novo_investimento = Investimento(
            ticker=ticker,
            nome=nome,
            quantidade=quantidade,
            preco_medio=preco_medio,
            tipo_operacao=tipo_operacao,
            data_operacao=data_operacao,
            corretora_id=corretora_id,
            tipo=tipo,
            user_id=current_user.id
        )
        db.session.add(novo_investimento)
        db.session.commit()
        return jsonify({"success": True, "message": "Investimento adicionado com sucesso!"}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500


