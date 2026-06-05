class Trade:
    def __init__(self, pair, result, rr):
        self.pair = pair
        self.result = result
        self.rr = rr

    def __str__(self):
        return (
            f'{self.pair} | {self.result} | {self.rr}'
        )
