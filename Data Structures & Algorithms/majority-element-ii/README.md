## Majority Element II

**Độ khó:** Medium

---

Given an integer array of size `n`, find all elements that appear more than `&lfloor;n / 3&rfloor;` times.



 


Example 1:**



```

**Input:** nums = [3,2,3]
**Output:** [3]

```


Example 2:**



```

**Input:** nums = [1]
**Output:** [1]

```


Example 3:**



```

**Input:** nums = [1,2]
**Output:** [1,2]

```


 


**Constraints:**





	- `1 4`

	- `-109 9`




 


**Follow up:** Could you solve the problem in linear time and in `O(1)` space?

---
## Gợi ý (Hints)

<details>
<summary><b>Gợi ý 1</b></summary>

Think about the possible number of elements that can appear more than ⌊ n/3 ⌋ times in the array.

</details>

<details>
<summary><b>Gợi ý 2</b></summary>

It can be at most two. Why?

</details>

<details>
<summary><b>Gợi ý 3</b></summary>

Consider using Boyer-Moore Voting Algorithm, which is efficient for finding elements that appear more than a certain threshold.

</details>

