# Hand check of label-bearing errors

Share of sampled objects per verdict, with Wilson 95% intervals. 'wrong or ambiguous' = gold_wrong + ambiguous.

| group | n | gold_ok | gold_wrong | ambiguous | unsure | wrong or ambiguous | model label also ok |
|---|---|---|---|---|---|---|---|
| all | 100 | 56 (56%; 46-65) | 5 (5%; 2-11) | 39 (39%; 30-49) | 0 (0%; 0-4) | 44 (44%; 35-54) | 39 (39%; 30-49) |
| b_eq_a | 3 | 2 (67%; 21-94) | 1 (33%; 6-79) | 0 (0%; 0-56) | 0 (0%; 0-56) | 1 (33%; 6-79) | 1 (33%; 6-79) |
| borrowed | 36 | 19 (53%; 37-68) | 1 (3%; 0-14) | 16 (44%; 30-60) | 0 (0%; 0-10) | 17 (47%; 32-63) | 15 (42%; 27-58) |
| in_image | 36 | 22 (61%; 45-75) | 0 (0%; 0-10) | 14 (39%; 25-55) | 0 (0%; 0-10) | 14 (39%; 25-55) | 13 (36%; 22-52) |
| invented | 25 | 13 (52%; 33-70) | 3 (12%; 4-30) | 9 (36%; 20-55) | 0 (0%; 0-13) | 12 (48%; 30-67) | 10 (40%; 23-59) |

Verdict x model_label_ok:

| verdict | model label also ok | model label not ok |
|---|---|---|
| gold_ok | 0 | 56 |
| gold_wrong | 3 | 2 |
| ambiguous | 36 | 3 |
| unsure | 0 | 0 |

Reasons (an item can have more than one):

| reason | items | verdicts |
|---|---|---|
| occluded | 2 | gold_ok 2 |
| two objects in box | 7 | ambiguous 7 |
| related object, recoded to ambiguous | 22 | ambiguous 22 |
