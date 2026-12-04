from collections import defaultdict
from typing import List, Dict


def count_chars(s: str) -> Dict[str, int]:
    required_map = defaultdict(int)

    for string in s:
        if string in required_map:
            required_map[string] += 1
        else:
            required_map[string] = 1
    return required_map



def nested_list_to_dict(nums: List[List[int]]) -> Dict[int, List[int]]:
    required_map = defaultdict(list)

    # important thing to learn here why to extend instead of simply = to the sliced list
    for sublist in nums:
        required_map[sublist[0]].extend(sublist[1:])

    return required_map



# do not modify below this line
print(count_chars("hello"))
print(count_chars("helloworld"))
print(count_chars("areallylongstringwhyareyoureadingthishahalol"))

print(nested_list_to_dict([[1, 2, 3], [4, 5, 6], [1, 4]]))
print(nested_list_to_dict([[1, 2, 3, 4], [4, 5, 6, 7], [1, 4, 5, 6]]))
print(nested_list_to_dict([[5, 2, 3, 4, 5], [4, 5, 6, 7, 8], [5, 6, 7, 8, 9]]))
print(nested_list_to_dict([[3, 2, 3, 4, 5], [4, 5, 6, 7, 8], [5, 6, 7, 8]]))
