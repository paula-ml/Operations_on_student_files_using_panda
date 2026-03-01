import pandas as pd
from pathlib import Path
Base_Path = Path(__file__).parent
csv_file = Base_Path / "student.csv"
df = pd.read_csv(csv_file)
#1- we will print the students with grade more than 85
threshold = 85
the_top_student = df[df['Score']>threshold]
print(the_top_student)
#2- now we will put a new column called Passed 
df["Passed"] = df["Score"] >= 60
print(df)
#3- we will Sort in descending order and place the result in a new file.
df_sort = df.sort_values(by="Score" , ascending=False)
Out_csv_file = Base_Path / "new_student.csv"
df_sort.to_csv(Out_csv_file,index=False)
#5-  now we will add a new item called city inside student.csv and will see the mean and know how many student in the same city 
df['City'] = ['cairo','alex','mansoura','cairo']
summary = df.groupby('City').agg(
    num_students = ('Name','count'),
    avg_score = ('Score','mean')
)
summary_sorted = summary.sort_values(by='avg_score',ascending=False)
summary_file =  Base_Path / "summary.csv"
summary_sorted.to_csv(summary_file,index=False)