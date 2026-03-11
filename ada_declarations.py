basic_declaration::= object_declaration | number_declaration | type_declaration | subtype_declaration | subprogram_declaration | package_declaration | task_declaration | generic_declaration | exception_declaration | generic_instantiation | renaming_declaration | deferred_constant_declaration.
object_declaration::= identifier_list ":" O("constant") subtype_indication O(":=" expression)";" | identifier_list ":" O("constant") constrained_array_definition O(":=" expression)";".
number_declaration::= identifier_list ":" "constant" ":=" universal_static_expression";".
identifier_list::= identifier #("," identifier).
type_declaration::= full_type_declaration | incomplete_type_declaration | private_type_declaration.
full_type_declaration::= "type" identifier O(discriminant_part) "is" type_definition";".
type_definition::= enumeration_type_definition | integer_type_definition | real_type_definition | array_type_definition | record_type_definition | access_type_definition | derived_type_definition.

subtype_declaration::= "subtype" identifier "is" subtype_indication";".
subtype_indication::= type_mark O(constraint).
type_mark::= type_name | subtype_name.
constraint::= range_constraint | floating_point_constraint | fixed_point_constraint | index_constraint | discriminant_constraint.

derived_type_definition::= "new" subtype_indication.

range_constraint::= "range" range.
range::= range_attribute | simple_expression ".." simple_expression.

enumeration_type_definition::= "("enumeration_literal_specification #("," enumeration_literal_specification)")".
enumeration_literal_specification::= enumeration_literal.
enumeration_literal::= identifier | character_literal.

integer_type_definition::= range_constraint.

real_type_definition::= floating_point_constraint | fixed_point_constraint.

floating_point_constraint::= floating_accuracy_definition O(range_constraint).
floating_accuracy_definition::= "digits" static_simple_expression.

fixed_point_constraint::= fixed_accuracy_definition O(range_constraint).
fixed_accuracy_definition::= "delta" static_simple_expression.

array_type_definition::= unconstrained_array_definition | constrained_array_definition.
unconstrained_array_definition::= "array("index_subtype_definition #("," index_subtype_definition)")" "of" component_subtype_indication.
constrained_array_definition::= "array" index_constraint "of" component_subtype_indication.
index_subtype_definition::= type_mark "range <>".
index_constraint::= "("discrete_range #("," discrete_range)")".
discrete_range::= discrete_subtype_indication | range.

record_type_definition::= "record" component_list "end record".
component_list::= component_declaration #(component_declaration) | #(component_declaration) variant_part | "null" ";".
component_declaration::= identifier_list ":" component_subtype_definition O(":=" expression)";".
component_subtype_definition::= subtype_indication.

discriminant_part::= "("discriminant_specification #(";" discriminant_specification)")".
discriminant_specification::= identifier_list ":" type_mark O(":=" expression).

discriminant_constraint::= "("discriminant_association #("," discriminant_association)")".
discriminant_association::= O(discriminant_simple_name #( "|" discriminant_simple_name "=>") ) expression.

variant_part::= "case" discriminant_simple_name "is" variant #(variant) "end case;".
variant::= "when" choice #( "|" choice) "=>" component_list.
choice::= simple_expression | discrete_range | "others" | component_simple_name .

access_type_definition::= "access" subtype_indication.

incomplete_type_declaration::= "type" identifier O(discriminant_part)";".

declarative_part::= #(basic_declarative_item) #(later_declarative_item).
basic_declarative_item::= basic_declaration | representation_clause | use_clause.
later_declarative_item::= body | subprogram_declaration | package_declaration | task_declaration | generic_declaration | use_clause | generic_instantiation.
body::= proper_body | body_stub.
proper_body::= subprogram_body | package_body | task_body.
