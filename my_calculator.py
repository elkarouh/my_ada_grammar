"""A basic calculator.

Example usage:
    $ python calculator.py 123
    123
    $ python calculator.py 1 + 6 / 3
    3.0
    $ python calculator.py '(2 + 9) / 3'
    3.6666666666666665
    $ python calculator.py 1 + 6 /
    UnexpectedEOF: Expected number or brace '(' but reached end of file
    $ python calculator.py '1 + 7) / 4 + 6'
    InvalidSyntax: ) / 4 + 6
    $ python calculator.py '1 + 7 - / 4 + 6'
    UnexpectedToken: Expected number or brace '(' but got div '/'
"""


import sys

from my_tokenstream import TokenStream, recursive_descent, NUMBER

class sum:
    """
    SUM = PROD ( ('+'|'-') PROD)
    """
    def __init__(self, left, right, type):
        self.left = left
        self.right = right
        self.type = type
    @recursive_descent
    def parse(cls, stream, sentinel=None) -> float:
        # print(f"INITIAL {stream.index=} {stream.leftover=}{stream.tokens=}")
        left = product.parse(stream)
        if stream.probe("+"):
            right = product.parse(stream)
            if right is None:
                raise InvalidSyntax("second operand expected for +")
            return cls(left, right, "+")
        elif stream.probe("-"):
            right = product.parse(stream)
            if right is None:
                raise InvalidSyntax("second operand expected for -")
            return cls(left, right, "-")
        else:
            return left
    def to_value(self):
        if self.type == "+":
            return self.left.to_value()+self.right.to_value()
        else:
            return self.left.to_value()-self.right.to_value()

class product:
    """
    PROD = VALUE ( ('*'|'/') VALUE)
    """
    def __init__(self, left, right, type):
        self.left = left
        self.right = right
        self.type = type
    @recursive_descent
    def parse(cls, stream, sentinel=None) -> float:
        left = value.parse(stream)
        if stream.probe("*"):
            right = value.parse(stream)
            if right is None:
                raise InvalidSyntax("second operand expected for *")
            return cls(left,right,"*")
        elif stream.probe("/"):
            right = value.parse(stream)
            if right is None:
                raise InvalidSyntax("second operand expected for /")
            return cls(left,right,"/")
        else:
            return left
    def to_value(self):
        if self.type == "*":
            return self.left.to_value()*self.right.to_value()
        else:
            return self.left.to_value()/self.right.to_value()

class value:
    """
    VALUE = NUMBER | '(' SUM ')'
"""
    def __init__(self,val):
        self.val = val.value
    @recursive_descent
    def parse(cls, stream, sentinel=None):
        if number:=stream.probe_NUMBER():
            return cls(number)
        elif stream.probe("("):
            res = sum.parse(stream)
            stream.expect(")")
            return res
        else:
            return None
    def to_value(self):
        return int(self.val)


if __name__ == "__main__":
    stream = TokenStream("6+(3*8)")
    stream = TokenStream("(2+9)/3+7")
    stream.DEBUG=True
    result = sum.parse(stream)
    print(result.to_value())
