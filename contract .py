from genlayer import *

@gl_contract
class BayramPuan:
    def init(self):
        self.msg = "Yalova Testnet Basarili"

    @gl_export
    def check_status(self) -> str:
        return self.msg
