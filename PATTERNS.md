# 🧠 NeetCode 150 — Pattern Cheat Sheet

A personal log of problem-solving patterns, triggers, and plain-English recipes for placement interview prep.

---

## 1. Arrays & Hashing

### Contains Duplicate (Easy)
* **Trigger:** Checking if any item appears more than once in a list.
* **Pattern:** Hash Set (`set()`).
* **Recipe:** Loop through the list once. If `num` is already in `seen`, return `True`; otherwise `seen.add(num)`.

* ### Contains Duplicate II (Easy)
* **Trigger:** Checking if two identical items appear within at most `k` indices of each other.
* **Pattern:** Sliding Window Hash Set (`window = set()`).
* **Recipe:** Loop through indices `i` with `range(len(nums))`. If `nums[i]` is already in `window`, return `True`; otherwise `window.add(nums[i])` and if `len(window) > k`, run `window.remove(nums[i - k])`. Return `False` at the end.

### Intersection of Two Arrays (Easy)
* **Trigger:** Finding unique elements that appear in both of two given lists.
* **Pattern:** Two Hash Sets (`set(nums1)` + `result_set = set()`).
* **Recipe:** Convert `nums1` into a `set` for instant lookup, loop through `nums2` adding any match (`if num in nums1`) into `result_set` to prevent duplicates, and return `list(result_set)`.

### Valid Anagram (Easy)
* **Trigger:** Checking if two strings use the exact same characters the exact same number of times.
* **Pattern:** Hash Map Frequency Counter (`{}`).
* **Recipe:** Check `len(s) == len(t)` first. Tally character counts for both strings using `count.get(char, 0) + 1`, then return `countS == countT`.

### Two Sum (Easy)
* **Trigger:** Finding two numbers in a list that add up to a specific `target` and returning their indices.
* **Pattern:** One-Pass Hash Map (`{number: index}`).
* **Recipe:** Loop through indices `i`. Calculate `difference = target - nums[i]`. If `difference` is in `seen`, return `[seen[difference], i]`; otherwise save `seen[nums[i]] = i`.

* ### Jewels and Stones (Easy)
* **Trigger:** Counting how many items in a second list/string match any valid item from a first list/string (allowing repeats).
* **Pattern:** Hash Set (`set(jewels)`) + Integer Counter (`count = 0`).
* **Recipe:** Convert `jewels` into a `set` for instant lookup, initialize `count = 0`, loop through each character in `stones` incrementing `count += 1` whenever `char in jewel_set`, and return `count`.

### Group Anagrams (Medium)
* **Trigger:** Grouping words that are anagrams of each other into separate lists.
* **Pattern:** Sorted Fingerprint Key + Hash Map (`{sorted_word: [words]}`).
* **Recipe:** Sort each word alphabetically (`"".join(sorted(word))`) to create a shared key, append the original word to `groups[key]`, and return `list(groups.values())`.

### Top K Frequent Elements (Medium)
* **Trigger:** Finding the top `k` most frequent items in a list.
* **Pattern:** Frequency Counter + Key Sorting.
* **Recipe:** Tally votes in a dictionary (`store.get(num, 0) + 1`), sort keys by vote count descending (`sorted(store, key=store.get, reverse=True)`), and slice `[:k]`.

### Encode and Decode Strings (Medium)
* **Trigger:** Packing a list of strings into one string and unpacking it safely without getting tricked by special characters.
* **Pattern:** Length-Prefix Framing (`length#word`) + Two Pointers (`i`, `j`).
* **Recipe:** Encode as `str(len(word)) + "#" + word`. Decode using a `while` loop where `j` scans for `"#"`, reads `length = int(s[i:j])`, slices `s[j + 1 : j + 1 + length]`, and jumps `i` forward.

---

## 2. Two Pointers

### Remove Duplicates from Sorted Array (Easy)
* **Trigger:** Removing duplicates **in-place** from an already sorted array without creating a second list.
* **Pattern:** Writer (`k`) & Scout (`i`) Two Pointers.
* **Recipe:** Start Writer `k = 1`. Scan with Scout `i` from index `1`; whenever `nums[i] != nums[i - 1]`, write `nums[k] = nums[i]` and increment `k += 1`.
