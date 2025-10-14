import re

test_strings = ["ABC", "ABC\n", "ABC\r\n"]
pattern = r"^ABC$" # raw文字列にしてエスケープを意識させないように

print(f"--- パターン: '{pattern}' ---")
for s in test_strings:
    match = re.match(pattern, s) # re.matchは文字列の先頭からマッチを試みる
    # re.searchを使ってもいいけど、行頭・行末を試すならre.matchがより直感的かも
    print(f"文字列: '{s.replace('\n', '\\n').replace('\r', '\\r')}' にマッチするか？: {'はい' if match else 'いいえ'}")

print("\n--- パターン: 'ABC$' (行末にマッチ) ---")
pattern_end = r"ABC$"
for s in test_strings:
    match = re.search(pattern_end, s) # re.searchは文字列内のどこかにマッチを試みる
    print(f"文字列: '{s.replace('\n', '\\n').replace('\r', '\\r')}' にマッチするか？: {'はい' if match else 'いいえ'}")