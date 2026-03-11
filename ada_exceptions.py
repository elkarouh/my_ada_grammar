"""
exception_declaration::= identifier_list ":" "exception;".
11.2

exception_handler::= "when" exception_choice #(" | " exception_choice) "=>" sequence_of_statements.
exception_choice::= exception_name | "others".
11.3

raise_statement::= "raise" O(exception_name)";".
"""
