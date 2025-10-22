from exa_py import Exa

exa = Exa('Your_KEY_Here')

query = input('Search here: ')

response = exa.search(
  query,
  num_results=10,
  type='keyword',
  include_domains=['https://www.instagram.com'],
)

print(response)
for result in response.results:
  print(f'Title: {result.title}')
  print(f'URL: {result.url}')
  print()
