"""A simplistic json parser.

Example usage:
    $ python json.py
    > [1, 2, 3, "hello"]
    [1, 2, 3, 'hello']
    > {
    .   "foo": "bar",
    .   "something": {"else": [42]}
    . }
    {'foo': 'bar', 'something': {'else': [42]}}
    > {"this": "\"that\""}
    {'this': '"that"'}
    > [}
    UnexpectedToken: Expected curly '{', bracket '[', string or number but got curly '}'
"""
from rich.traceback import install
install()
from my_tokenstream import TokenStream, recursive_descent
from my_lexer import unquote_string
import textwrap
class json:
    """
    JSON = OBJECT | ARRAY
    """
    @recursive_descent
    def parse(cls, stream: TokenStream):
        if (res:=j_object.parse(stream)) is None:
            res = j_array.parse(stream)
        return res

class j_object:
    """
    OBJECT = "{" MEMBERS+ "}"
    """
    def __init__(self, members=[]):
        self.members=members
    @recursive_descent
    def parse(cls, stream: TokenStream):
        if stream.probe("{"):
            if stream.probe("}"):
                return cls()
            if (members:=j_members.parse(stream)) is not None:
                stream.expect("}")
            else:
                raise InvalidSyntax("sssss")
            return cls(members)
        else:
            return None
    def to_py(self) -> str:
        if not self.members:
            output="{}"
        else:
            output="{\n"
            output+= textwrap.indent(self.members.to_py(), "  ")
            output+="\n}"
        return output
class j_members:
    """
    MEMBERS = PAIR | PAIR ',' MEMBERS
    """
    def __init__(self, pairs):
        self.pairs=pairs
    @recursive_descent
    def parse(cls, stream: TokenStream):
        if (pair:=j_pair.parse(stream)) is None:
            return None
        pairs=[pair]
        while stream.probe(","):
            pair=j_pair.parse(stream)
            if pair is None:
                raise InvalidSyntax("xxx")
            pairs.append(pair)
        return cls(pairs)
    def to_py(self):
        return ",\n".join(pair.to_py() for pair in self.pairs)
class j_pair:
    """
    PAIR= STRING ':' VALUE
    """
    def __init__(self, key, value):
        self.key=key
        self.value=value
    @recursive_descent
    def parse(cls, stream: TokenStream):
        if key:=stream.probe_STRING():
            if stream.probe(":"):
                value=j_value.parse(stream)
                if value is None:
                    raise InvalidSyntax("www")
                return cls(unquote_string(key.value),value)
            else:
                return None
        else:
            return None
    def to_py(self):
        return f'"{self.key}":{self.value.to_py()}'

class j_array:
    """
    ARRAY = '[' elements+ ']'
    """
    def __init__(self, elements=[]):
        self.elements=elements
    @recursive_descent
    def parse(cls, stream: TokenStream):
        if stream.probe("["):
            if stream.probe("]"):
                return cls()
            elements=j_elements.parse(stream)
            stream.expect("]")
            return cls(elements)
        else:
            return None
    def to_py(self) -> str:
        if not self.elements:
            output="[]"
        else:
            output="[\n"
            output+= textwrap.indent(self.elements.to_py(), "  ")
            output+="\n]"
        return output

class j_elements:
    """
    ELEMENTS = VALUE | VALUE ',' ELEMENTS
    """
    def __init__(self, elements):
        self.elements=elements
    @recursive_descent
    def parse(cls, stream: TokenStream):
        if (value:=j_value.parse(stream)) is None:
            return None
        values=[value]
        while stream.probe(","):
            value=j_value.parse(stream)
            if value is None:
                raise InvalidSyntax("xxx")
            values.append(value)
        return cls(values)
    def to_py(self):
        return ", ".join(el.to_py() for el in self.elements)

class j_value:
    """
    VALUE= STRING | NUMBER | OBJECT | ARRAY | 'true' | 'false' | 'null'
    """
    def __init__(self,value):
        self.value=value
    @recursive_descent
    def parse(cls, stream: TokenStream):
        if tok:=stream.probe_STRING():
            return cls('"'+unquote_string(tok.value)+'"')
        elif tok:=stream.probe_NUMBER():
            return cls(tok.value)
        elif tok:=stream.probe("true"): # false null
            return cls(tok.value)
        elif res:=j_object.parse(stream):
            return res
        else:
            return j_array.parse(stream)
    def to_py(self):
        return self.value
if __name__ == "__main__":
    expression="[1,2,3]"
    expression=""" {
       "foo": "bar",
       "something": {"else": [42]}
     }
    """
    from my_lexer import INDENT,DEDENT,NEWLINE, NL
    stream = TokenStream(expression, ignored_types=[INDENT, DEDENT, NEWLINE, NL])
    stream.DEBUG=True
    ast=json.parse(stream)
    print(ast.to_py())
