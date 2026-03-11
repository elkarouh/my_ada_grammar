"""
generic_declaration::= generic_specification";".
generic_specification::= generic_formal_part subprogram_specification | generic_formal_part package_specification.
generic_formal_part::= "generic" #(generic_parameter_declaration).
generic_parameter_declaration::= identifier_list ":" O("in" O("out" )) type_mark O(":=" expression)";" | "type" identifier "is" generic_type_definition";" | private_type_declaration | "with" subprogram_specification O("is" name)";" | "with" subprogram_specification O("is <>")";".
generic_type_definition::= "(<>)" | "range <>" | "digits <>" | "delta <>" | array_type_definition | access_type_definition.
generic_instantiation::= "package" identifier "is" "new" generic_package_name O(generic_actual_part)";" | "procedure" identifier "is" "new" generic_procedure_name O(generic_actual_part)";" | "function" designator "is" "new" generic_function_name O(generic_actual_part)";".
generic_actual_part::= "("generic_association #("," generic_association)")".
generic_association::= O(generic_formal_parameter "=>") generic_actual_parameter.
generic_formal_parameter::= parameter_simple_name | operator_symbol.
generic_actual_parameter::= expression | variable_name | subprogram_name | entry_name | type_mark.
12.3

generic_instantiation::= "package" identifier "is" "new" generic_package_name O(generic_actual_part)";" | "procedure" identifier "is" "new" generic_procedure_name O(generic_actual_part)";" | "function" designator "is" "new" generic_function_name O(generic_actual_part)";".
generic_actual_part::= "("generic_association #("," generic_association)")".
generic_association::= O(generic_formal_parameter "=>") generic_actual_parameter.
generic_formal_parameter::= parameter_simple_name | operator_symbol.
"""
