"""
sequence_of_statements::= statement #(statement).
statement::= #(label) simple_statement | #(label) compound_statement.
simple_statement::= null_statement | assignment_statement | procedure_call_statement | exit_statement | return_statement | goto_statement | entry_call_statement | delay_statement | abort_statement | raise_statement | code_statement.
compound_statement::= if_statement | case_statement | loop_statement | block_statement | accept_statement | select_statement.
label::= "<<"label_simple_name">>".
null_statement::= "null" ";".

assignment_statement::= variable_name ":=" expression";".

if_statement::= "if" condition "then" sequence_of_statements #("elsif" condition "then" sequence_of_statements) O("else" sequence_of_statements ) "end if;".
condition::= boolean_expression.

case_statement::= "case" expression "is" case_statement_alternative #(case_statement_alternative) "end case;".
case_statement_alternative::= "when" choice #(" | " choice ) "=>" sequence_of_statements.

loop_statement::= O(loop_simple_name":") O(iteration_scheme) "loop" sequence_of_statements "end loop" O(loop_simple_name)";".
iteration_scheme::= "while" condition | "for" loop_parameter_specification.
loop_parameter_specification::= identifier "in" O("reverse") discrete_range.

block_statement::= O(block_simple_name":") O("declare" declarative_part) "begin" sequence_of_statements O("exception" exception_handler #(exception_handler)) "end" O(block_simple_name)";".

exit_statement::= "exit" O(loop_name) O("when" condition)";".

return_statement::= "return" O(expression)";".
"""

