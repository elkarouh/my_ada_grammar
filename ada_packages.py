"""
package_declaration::= package_specification";".
package_specification::= "package" identifier "is" #(basic_declarative_item) O("private" #(basic_declarative_item) ) "end" O(package_simple_name).
package_body::= "package body" package_simple_name "is" O(declarative_part) O("begin" sequence_of_statements O("exception" exception_handler #(exception_handler))) "end" O(package_simple_name)";".
7.4

private_type_declaration::= "type" identifier O(discriminant_part) "is" O("limited") "private;".
"""
