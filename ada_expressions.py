from my_lexer import recursive_descent

class name:
    """
    name ::=
      direct_name | explicit_dereference
      | indexed_component | slice
      | selected_component | attribute_reference
      | type_conversion | function_call
      | character_literal
    """
    @recursive_descent
    def parse(cls, s):
        for rule in (direct_name, explicit_dereference, indexed_component, slice,
            selected_component, attribute_reference, type_conversion,
            function_call, character_literal
            ):
            if ast:=rule.parse(s):
                return ast
        return None

name::= simple_name | character_literal | operator_symbol | indexed_component | slice | selected_component | attribute.
simple_name::= identifier.
prefix::= name | function_call.
4.1.1

indexed_component::= prefix"("expression #("," expression)")".
4.1.2

slice::= prefix"("discrete_range")".
4.1.3

selected_component::= prefix"."selector.
selector::= simple_name | character_literal | operator_symbol | "all".
4.1.4

attribute::= prefix"'"attribute_designator.
attribute_designator::= simple_name O("("universal_static_expression")").
4.3

aggregate::= "("component_association #("," component_association)")".
component_association::= O(choice #("|" choice) "=>") expression.
4.4

expression::= relation #("and" relation) | relation #("and then" relation) | relation #("or" relation) | relation #("or else" relation) | relation #("xor" relation).
relation::= simple_expression O(relational_operator simple_expression) | simple_expression O("not") "in" range | simple_expression O("not") "in" type_mark.
simple_expression::= O(unary_adding_operator) term #(binary_adding_operator term).
term::= factor #(multiplying_operator factor).
factor::= primary O("**" primary) | "abs" primary | "not" primary.
primary::= numeric_literal | "null" | aggregate | string_literal | name | allocator | function_call | type_conversion | qualified_expression | "("expression")".
4.5

logical_operator::= "and" | "or" | "xor".
relational_operator::= "=" | "/=" | "<" | "<=" | ">" | ">=".
binary_adding_operator::= "+" | "-" | "&".
unary_adding_operator::= "+" | "-".
multiplying_operator::= "*" | "/" | "mod" | "rem".
highest_precedence_operator::= "**" | "abs" | "not".
4.6

type_conversion::= type_mark"("expression")".
4.7

qualified_expression::= type_mark"'("expression")" | type_mark"'"aggregate.
4.8

