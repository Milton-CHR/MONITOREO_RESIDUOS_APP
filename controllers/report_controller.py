class ReportController:

    selected_status = None

    @classmethod
    def set_status(cls, status):
        cls.selected_status = status

    @classmethod
    def clear_status(cls):
        cls.selected_status = None