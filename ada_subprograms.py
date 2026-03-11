"""
subprogram_declaration::= subprogram_specification";".
subprogram_specification::= "procedure" identifier O(formal_part) | "function" designator O(formal_part) "return" type_mark.
designator::= identifier | operator_symbol.
operator_symbol::= string_literal.
formal_part::= "("parameter_specification #(";" parameter_specification)")".
parameter_specification::= identifier_list ":" modetype_mark O(":="expression).
mode::= O("in") | "in out" | "out".
6.3

subprogram_body::=subprogram_specification "is" O(declarative_part) "begin" sequence_of_statements O("exception" exception_handler #(exception_handler)) "end" O(designator)";".
6.4

procedure_call_statement::= procedure_name O(actual_parameter_part)";".
function_call::= function_name O(actual_parameter_part).
actual_parameter_part::= "("parameter_association #("," parameter_association)")".
parameter_association::= O(formal_parameter "=>") actual_parameter.
formal_parameter::= parameter_simple_name.
"""
