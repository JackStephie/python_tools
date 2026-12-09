import sys
print("1.成绩录入")
print("2.成绩查询")
print("3.算出平均分并打印")
print("4.退出")
name_scores={}
while(True):
    choice=int(input("请输入选项:"))
    if choice==4:
        sys.exit()
    elif choice==1:
        name=input("请输入姓名：")
        score=int(input("请输入分数:"))       
        name_scores[name]=score
    elif choice==2:
        for name,score in name_scores.items():
            print(f"{name}考了{score}分")
    else:
        avg_scores=sum(name_scores.values())/len(name_scores)
        print(f"平均分是{avg_scores}")