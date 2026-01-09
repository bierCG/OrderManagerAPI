pl_routes_pedido = {
    'register_order': {
        'cliente': 1,
        'data': '2025-12-10 10:00:00',
        'itens': [
            {'produto': 1, 'quantidade': 1},
            {'produto': 2, 'quantidade': 1}
        ]
    },
    'produto_nao_existe': {
        'cliente': 1,
        'data': '2025-12-10 10:00:00',
        'itens': [
            {'produto': 10, 'quantidade': 1},
            {'produto': 2, 'quantidade': 1}
        ]
    }
}

pl_services_pedido = {
    'pedido_vazio': {
        'cliente': 1,
        'data': '2025-12-10 10:00:00',
        'itens': []
    },
    'cliente_inexistente': {
        'cliente': 9,
        'data': '2025-12-10 10:00:00',
        'itens': [
            {'produto': 1, 'quantidade': 100},
            {'produto': 2, 'quantidade': 1}
        ]
    },
    'cliente_inativo': {
        'cliente': 22,
        'data': '2025-12-10 10:00:00',
        'itens': [
            {'produto': 1, 'quantidade': 100},
            {'produto': 2, 'quantidade': 1}
        ]
    },
    'estoque_insuficiente': {
        'cliente': 1,
        'data': '2025-12-10 10:00:00',
        'itens': [
            {'produto': 1, 'quantidade': 1000},
            {'produto': 2, 'quantidade': 1}
        ]
    },
    'produto_inexistente': {
        'cliente': 1,
        'data': '2025-12-10 10:00:00',
        'itens': [
            {'produto': 200, 'quantidade': 1},
            {'produto': 200, 'quantidade': 1}
        ]
    }
}

pl_repository_pedidos = {
    'cliente_vazio': {
        'cliente': 1,
        'data': '2025-12-10 10:00:00',
        'itens': [
            {'produto': 1, 'quantidade': 100},
            {'produto': 2, 'quantidade': 1}
        ]
    }
}