# Blind-check prompts

Use these when a claim matters (a number, a citation, a "no errors" verdict) and a second look is needed.
Asking the same model, in the same conversation, to "check again" is not a second look: without external
feedback, self-correction can make answers worse (Huang et al., 2024), and models tend to favor text they
recognize as their own (Panickssery et al., 2024). Correction works when it rests on external evidence,
such as tests that actually ran (Shinn et al., 2023).

## 1. Blind re-solve (new conversation, no previous answer)

```
Solve this from scratch. Here is the task and the grading criteria. Do not assume any previous answer is
correct; show the evidence for each step.
Task: [paste]
Criteria: [paste]
```

```
以下是題目和評分標準，請你從頭獨立作答，列出每一步的依據。不要假設任何既有答案是對的。
題目：【貼上】
評分標準：【貼上】
```

## 2. External evidence only

```
Compare the two answers below. List only differences that can be checked externally: which test to run,
which primary source to read, which calculation to redo. Do not substitute your opinion for evidence.
Answer A: [paste]
Answer B: [paste]
```

```
請比對下面兩份答案，只列出「可以用外部方式驗證」的差異：要跑哪個測試、查哪個原始來源、用哪個算式驗算。
不要用你的判斷代替證據。
答案 A：【貼上】
答案 B：【貼上】
```

## 3. Anonymous review by a different model

```
Here is an answer from an unknown author. Find the 3 places most likely to be wrong and say how to verify
each. If you find none, list what you checked.
Answer: [paste]
```

```
這是一份不知道誰寫的答案。請找出最可能錯的 3 個地方，每個都說明要怎麼驗證。找不到錯也要說你檢查了哪些地方。
答案：【貼上】
```

## References

- Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). Large language
  models cannot self-correct reasoning yet. ICLR 2024. arXiv:2310.01798.
- Panickssery, A., Bowman, S. R., & Feng, S. (2024). LLM evaluators recognize and favor their own
  generations. NeurIPS 2024. arXiv:2404.13076.
- Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S. (2023). Reflexion: Language agents with
  verbal reinforcement learning. NeurIPS 2023.

Prompts adapted from the "盲檢包" newsletter (AI 一分鐘懂, 快報 35, 2026-12-15).
