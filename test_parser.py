from nlp_parser import parse_query

# Test a query
query = "How much did we spend in March 2022?"
parsed_data = parse_query(query)

print(parsed_data)