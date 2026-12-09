for i in range(1, 10):        # i 从 1 到 9，每行换一个
    for j in range(1, i):   # 这里该写到哪为止？问自己：第 i 行要几个？
        print(f"{j}*{i}={j*i}", end="\t"*2)   # end="\t" 让它们待在同一行
    print()                   # 内层跑完，换行