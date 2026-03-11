"""
task_declaration::= task_specification";".
task_specification::= "task" O("type") identifier O("is" #(entry_declaration) #(representation_clause) "end" O(task_simple_name)).
task_body::= "task body" task_simple_name "is" O(declarative_part) "begin" sequence_of_statements O("exception" exception_handler #(exception_handler)) "end" O(task_simple_name)";".
9.5

entry_declaration::= entry identifier O("("discrete_range")") O(formal_part)";".
entry_call_statement::= entry_name O(actual_parameter_part)";".
accept_statement::= "accept" entry_simple_name O("("entry_index")") O(formal_part) O("do" sequence_of_statements "end" O(entry_simple_name))";".
entry_index::= expression.
9.6

delay_statement::= delay simple_expression";".
9.7

select_statement::= selective_wait | conditional_entry_call | timed_entry_call.
9.7.1

selective_wait::= "select" select_alternative #("or" select_alternative) O("else" sequence_of_statements ) "end select;".
select_alternative::= O("when" condition "=>") selective_wait_alternative.
selective_wait_alternative::= accept_alternative | delay_alternative | terminate_alternative.
accept_alternative::= accept_statement O(sequence_of_statements).
delay_alternative::= delay_statement O(sequence_of_statements).
terminate_alternative::= "terminate;".
conditional_entry_call::= "select" entry_call_statement O(sequence_of_statements) "else" sequence_of_statements "end select;". 9.7.3
timed_entry_call::= "select" entry_call_statement O(sequence_of_statements) "or" delay_alternative "end select;".
9.10

"""
