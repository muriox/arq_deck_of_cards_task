class TransactionLogger:

    def __init__(self):
        self.logs = []

    def info(self, message):
        self.logs.append(message)

    def print_logs(self):
        print()
        print("TRANSACTION LOG")

        for index, log in enumerate(self.logs, start=1):
            print( f"{index}. {log}" )