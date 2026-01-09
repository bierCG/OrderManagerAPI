class RepositoryException(Exception):
    status_code = 500
    detail = 'Erro no banco'

    def __init__(self, error_msg, detail: str | None = None):
        super().__init__(detail or self.detail)
        if detail:
            self.detail = detail
            self.error_msg = error_msg