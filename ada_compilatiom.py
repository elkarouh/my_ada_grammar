compilation := compilation_unit*
compilation_unit := context_clause (library_unit | secondary_unit)
library_unit := subprogram_declaration | package_declaration | generic_declaration | generic_instantiation | subprogram_body.
secondary_unit := library_unit_body | subunit
library_unit_body := subprogram_body | package_body

context_clause := (with_clause (use_clause)*)*.
with_clause := "with" unit_simple_name ("," unit_simple_name)* ";"
body_stub := subprogram_specification "is separate;" | "package body" package_simple_name "is separate;" | "task body" task_simple_name "is separate;"
