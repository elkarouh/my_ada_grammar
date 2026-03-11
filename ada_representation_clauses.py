"""
13.1
representation_clause::= type_representation_clause | address_clause.
type_representation_clause::= length_clause | enumeration_representation_clause | record_representation_clause.
13.2

length_clause::= "for" attribute "use" simple_expression";".
13.3

enumeration_representation_clause::= "for" type_simple_name "use" aggregate";".
13.4

record_representation_clause::= "for" type_simple_name "use" "record" O(alignment_clause) #(component_clause) "end record;".
alignment_clause::= "at mod" static_simple_expression";".
component_clause::= component_name "at" static_simple_expression "range" static_range";".
13.5

address_clause::= "for" simple_name "use at" simple_expression";".
13.8

code_statement::= type_mark"'"record_aggregate";".
"""
