"""
Pizzaria Sabor da Itália - Arquivo principal Flask
Execute com: python app.py
"""

from flask import Flask, render_template, request, jsonify, session
import json

# Cria a aplicação Flask
app = Flask(__name__)

# Chave secreta para usar sessões (em produção, use uma chave segura)
app.secret_key = "sabor-da-italia-2024"

# ── Dados simulados das pizzas ─────────────────────────────────────
# Em um projeto real, esses dados viriam de um banco de dados (ex: SQLite, PostgreSQL)
PIZZAS = [
    # Tradicionais
    {
        "id": 1,
        "nome": "Margherita",
        "descricao": "Molho de tomate, mozzarella fresca e manjericão. A clássica italiana.",
        "preco": 42.90,
        "categoria": "tradicionais",
        "emoji": "🍕",
        "mais_vendida": True,
    },
    {
        "id": 2,
        "nome": "Calabresa",
        "descricao": "Molho de tomate, mozzarella, calabresa artesanal fatiada e cebola.",
        "preco": 46.90,
        "categoria": "tradicionais",
        "emoji": "🍕",
        "mais_vendida": True,
    },
    {
        "id": 3,
        "nome": "Portuguesa",
        "descricao": "Molho, mozzarella, presunto, ovos, cebola, pimentão e azeitonas.",
        "preco": 49.90,
        "categoria": "tradicionais",
        "emoji": "🍕",
        "mais_vendida": False,
    },
    {
        "id": 4,
        "nome": "Frango com Catupiry",
        "descricao": "Molho de tomate, mozzarella, frango desfiado temperado e catupiry original.",
        "preco": 52.90,
        "categoria": "tradicionais",
        "emoji": "🍕",
        "mais_vendida": True,
    },
    # Especiais
    {
        "id": 5,
        "nome": "Quatro Queijos",
        "descricao": "Molho branco, mozzarella, gorgonzola, parmesão e provolone.",
        "preco": 58.90,
        "categoria": "especiais",
        "emoji": "🧀",
        "mais_vendida": True,
    },
    {
        "id": 6,
        "nome": "Tartufo",
        "descricao": "Creme de trufas, mozzarella di bufala, rúcula e lascas de parmesão.",
        "preco": 79.90,
        "categoria": "especiais",
        "emoji": "🧀",
        "mais_vendida": False,
    },
    {
        "id": 7,
        "nome": "Prosciutto e Fichi",
        "descricao": "Presunto parma, figo fresco, gorgonzola, rúcula e mel de acácia.",
        "preco": 74.90,
        "categoria": "especiais",
        "emoji": "🧀",
        "mais_vendida": False,
    },
    {
        "id": 8,
        "nome": "Frutos do Mar",
        "descricao": "Camarão, lula, mariscos, molho de tomate, alho e azeite de ervas.",
        "preco": 82.90,
        "categoria": "especiais",
        "emoji": "🦐",
        "mais_vendida": False,
    },
    # Doces
    {
        "id": 9,
        "nome": "Nutella com Morango",
        "descricao": "Massa doce, Nutella cremosa, morangos frescos e açúcar de confeiteiro.",
        "preco": 48.90,
        "categoria": "doces",
        "emoji": "🍫",
        "mais_vendida": True,
    },
    {
        "id": 10,
        "nome": "Banana Caramelada",
        "descricao": "Banana, doce de leite artesanal, canela, nozes e coco ralado.",
        "preco": 44.90,
        "categoria": "doces",
        "emoji": "🍌",
        "mais_vendida": False,
    },
    {
        "id": 11,
        "nome": "Romeu e Julieta",
        "descricao": "Goiabada cremosa com mozzarella fresca. Combinação irresistível.",
        "preco": 42.90,
        "categoria": "doces",
        "emoji": "🍓",
        "mais_vendida": False,
    },
    # Bebidas
    {
        "id": 12,
        "nome": "Refrigerante Lata",
        "descricao": "Coca-Cola, Pepsi, Guaraná ou Sprite. Gelado na lata 350ml.",
        "preco": 6.90,
        "categoria": "bebidas",
        "emoji": "🥤",
        "mais_vendida": False,
    },
    {
        "id": 13,
        "nome": "Suco Natural 500ml",
        "descricao": "Laranja, limão, maracujá ou abacaxi. Feito na hora.",
        "preco": 12.90,
        "categoria": "bebidas",
        "emoji": "🍊",
        "mais_vendida": False,
    },
    {
        "id": 14,
        "nome": "Vinho Italiano",
        "descricao": "Chianti Classico 750ml. Perfeito para acompanhar sua pizza.",
        "preco": 89.90,
        "categoria": "bebidas",
        "emoji": "🍷",
        "mais_vendida": False,
    },
]

# Informações da pizzaria
INFO_PIZZARIA = {
    "nome": "Pizzaria Sabor da Itália",
    "telefone": "(11) 9 9876-5432",
    "whatsapp": "5511998765432",
    "email": "contato@sabordaitalia.com.br",
    "endereco": "Rua das Pizzas, 247 – Bela Vista, São Paulo – SP",
    "horario": "Seg–Qui 18h–23h | Sex–Sáb 18h–00h | Dom 12h–22h",
    "fundacao": 1998,
}


# ── Rotas ──────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Página inicial com banner e pizzas mais vendidas."""
    mais_vendidas = [p for p in PIZZAS if p["mais_vendida"]]
    return render_template("index.html", pizzas_destaque=mais_vendidas, info=INFO_PIZZARIA)


@app.route("/cardapio")
def cardapio():
    """Cardápio completo com filtro por categoria."""
    # Agrupa pizzas por categoria
    categorias = {
        "tradicionais": {"label": "Tradicionais", "emoji": "🍕", "itens": []},
        "especiais":    {"label": "Especiais",    "emoji": "⭐", "itens": []},
        "doces":        {"label": "Doces",        "emoji": "🍫", "itens": []},
        "bebidas":      {"label": "Bebidas",      "emoji": "🥤", "itens": []},
    }
    for pizza in PIZZAS:
        cat = pizza["categoria"]
        if cat in categorias:
            categorias[cat]["itens"].append(pizza)

    return render_template("cardapio.html", categorias=categorias, info=INFO_PIZZARIA)


@app.route("/sobre")
def sobre():
    """Página sobre a pizzaria."""
    return render_template("sobre.html", info=INFO_PIZZARIA)


@app.route("/contato", methods=["GET", "POST"])
def contato():
    """Página de contato com formulário."""
    mensagem_enviada = False
    erro = None

    if request.method == "POST":
        nome     = request.form.get("nome", "").strip()
        email    = request.form.get("email", "").strip()
        assunto  = request.form.get("assunto", "").strip()
        mensagem = request.form.get("mensagem", "").strip()

        # Validação básica dos campos
        if not nome or not email or not mensagem:
            erro = "Por favor, preencha todos os campos obrigatórios."
        elif "@" not in email:
            erro = "Por favor, informe um e-mail válido."
        else:
            # Aqui você salvaria no banco de dados ou enviaria o e-mail
            # Por enquanto, apenas simulamos o envio
            print(f"[CONTATO] De: {nome} <{email}> | Assunto: {assunto} | Msg: {mensagem}")
            mensagem_enviada = True

    return render_template(
        "contato.html",
        info=INFO_PIZZARIA,
        mensagem_enviada=mensagem_enviada,
        erro=erro,
    )


@app.route("/pedidos")
def pedidos():
    """Página de pedidos com carrinho."""
    # Envia todas as pizzas (exceto bebidas separadas) para o frontend
    pizzas_pedido = [p for p in PIZZAS]
    return render_template("pedidos.html", pizzas=pizzas_pedido, info=INFO_PIZZARIA)


# ── API JSON para o carrinho (usada pelo JavaScript) ──────────────

@app.route("/api/pizzas")
def api_pizzas():
    """Retorna todas as pizzas em formato JSON."""
    return jsonify(PIZZAS)


@app.route("/api/pizza/<int:pizza_id>")
def api_pizza(pizza_id):
    """Retorna uma pizza específica pelo ID."""
    pizza = next((p for p in PIZZAS if p["id"] == pizza_id), None)
    if pizza:
        return jsonify(pizza)
    return jsonify({"erro": "Pizza não encontrada"}), 404


@app.route("/api/pedido", methods=["POST"])
def api_pedido():
    """Recebe um pedido finalizado e retorna confirmação."""
    dados = request.get_json()

    if not dados or not dados.get("itens"):
        return jsonify({"sucesso": False, "mensagem": "Pedido vazio."}), 400

    itens   = dados["itens"]
    nome    = dados.get("nome", "Cliente")
    total   = sum(item["preco"] * item["quantidade"] for item in itens)

    # Em produção: salvar no banco de dados, notificar a cozinha, etc.
    numero_pedido = 1001  # Número fixo para demonstração

    print(f"[PEDIDO #{numero_pedido}] Cliente: {nome} | Total: R$ {total:.2f}")
    for item in itens:
        print(f"  - {item['quantidade']}x {item['nome']} = R$ {item['preco'] * item['quantidade']:.2f}")

    return jsonify({
        "sucesso": True,
        "numero_pedido": numero_pedido,
        "mensagem": f"Pedido #{numero_pedido} recebido! Tempo estimado: 40–50 min.",
        "total": round(total, 2),
    })


# ── Inicialização ──────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("  Pizzaria Sabor da Itália")
    print("  Servidor rodando em: http://localhost:5000")
    print("=" * 50)
    # debug=True recarrega automaticamente ao salvar o arquivo
    app.run(debug=True, host="0.0.0.0", port=5000)
