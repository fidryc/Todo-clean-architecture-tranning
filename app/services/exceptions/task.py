class TaskServiceException(Exception):
    def __init__(self, *args, status_code_http=None):
        self.status_code_http = status_code_http
        super().__init__(*args)