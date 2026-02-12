
import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.pyplot import subplots
import seaborn as sns

a=pd.read_csv('employees.csv')
b=pd.read_csv('departments.csv')
c=pd.read_csv('attendance.csv')
d=pd.read_csv('performance.csv')
e=pd.read_csv('leave.csv')



# f=pd.merge(a,b,on='department_id')
# g=pd.merge(f,c,on='employee_id')
# h=pd.merge(g,d,on='employee_id')
# i=pd.merge(h,e,on='employee_id')
# print(i.columns)


# print('\nEmployee Basic Analysis \n'.upper())


# print('Total empoloyess\n')
# print(a['employee_id'].count())
# print('------------------------------------------------------')

# print('Gender distribution (M/F)\n')
# mf=a.groupby('gender')['name'].count()
# print(mf)
# print('------------------------------------------------------')

# print('Department-wise employee count\n')
# f=pd.merge(a,b,on='department_id')
# print(f.groupby('department_name')['employee_id'].count())
# print('------------------------------------------------------')

# print('how much low salary and high salary \n')
# print('maxmum salary\n',a['salary'].max())
# print('minimum salary\n',a['salary'].min())
# print('------------------------------------------------------')


# print('\n Attendance Analysis \n'.upper())


# print('which one top performer most present days?\n')
# ea=pd.merge(a,c,on='employee_id')
# Attendance=ea['days_present'].max()
# ae=ea[ea['days_present']==Attendance]
# print(ae[['employee_id','name','days_present']])
# print('------------------------------------------------------')

# print('which one least performer most present days?\n')
# ea=pd.merge(a,c,on='employee_id')
# Attendance=ea['days_present'].min()
# ae=ea[ea['days_present']==Attendance]
# print(ae[['employee_id','name','days_present']])
# print('------------------------------------------------------')


# print('Department-wise average attendance\n')
# f=pd.merge(a,b,on='department_id')
# ad=pd.merge(f,c,on='employee_id')
# print(ad.groupby('department_name')['days_present'].mean())
# print('------------------------------------------------------')


# print('attendance and performance relation (correlation)\n')
# g=pd.merge(c,d,on='employee_id')
# g=g.drop(columns=['month','employee_id'])
# v=g.corr()
# print(v[['days_present','rating','projects_completed']].dropna())
# print('------------------------------------------------------')


# print('\n Performance Analysis \n'.upper())


# print('Highest performance rating employee\n')
# hp=d['rating'].max()
# ph=d[d['rating']==hp]
# print(ph[['employee_id','rating']])
# print('------------------------------------------------------')

# print('Who has completed the most projects?\n')
# p=pd.merge(a,d,on='employee_id')
# project=p['projects_completed'].max()
# pro=p[p['projects_completed']==project]
# print(pro[['employee_id','name','projects_completed']])
# print('------------------------------------------------------')

# print('Salary & performance rating correlation\n')
# s=pd.merge(a,d,on='employee_id')
# sr=s[['salary','rating']]
# sp=sr.corr()
# sns.heatmap(sp)
# plt.show()
# print(sp)
# print('------------------------------------------------------')

# print('Bonus distribution (mean/median/max)\n')
# eb=d['bonus'].agg(['mean','median','max'])
# print(eb)
# print('------------------------------------------------------')


# print('\nLeave Analysis\n'.upper())

# print('Most used leave type\n')
# print(e['leave_type'].max())
# print('------------------------------------------------------')

# print('Employee who took the most leave\n')
# el=pd.merge(a,e,on='employee_id')
# le=el['days'].max()
# print(el[el['days']==le])
# print('------------------------------------------------------')

# print('Leave days attendance impact (correlation)\n')
# al=pd.merge(c,e,on='employee_id')
# la=al[['days_present','days']]
# print(la.corr())
# print('------------------------------------------------------')


# print('\n Merged Data Insights \n'.upper())


# print('Average attendance per department\n')
# ad=pd.merge(a,b,on='department_id')
# da=pd.merge(ad,c,on='employee_id')
# print(da.groupby('department_name')['days_present'].mean())
# print('------------------------------------------------------')

# print('Average rating per department\n')
# ad=pd.merge(a,b,on='department_id')
# da=pd.merge(ad,d,on='employee_id')
# print(da.groupby('department_name')['rating'].mean())
# print('------------------------------------------------------')

# print('Average salary per department\n')
# f=pd.merge(a,b,on='department_id')
# print(f.groupby('department_name')['salary'].mean())
# print('------------------------------------------------------')

# print('High salary × low performance employees list\n')
# sp=pd.merge(a,d,on='employee_id')
# ps=sp[['salary','rating']].mean()
# # print(ps)
# re=sp[
#     (sp['salary']>ps['salary']) &
#     (sp['rating']<ps['rating']) ]
# print(re[['employee_id', 'name', 'salary', 'rating']])
# print('------------------------------------------------------')

# print('low salary × high performance employees list\n')
# sp=pd.merge(a,d,on='employee_id')
# ps=sp[['salary','rating']].mean()
# # print(ps)
# re=sp[
#     (sp['salary']<ps['salary']) &
#     (sp['rating']>ps['rating']) ]
# print(re[['employee_id','name','salary','rating']])
# print('------------------------------------------------------')

# print('High leave × low attendance × low rating employees list\n')
# ar=pd.merge(c,d,on='employee_id')
# ra=pd.merge(ar,e,on='employee_id')
# # print(ra)
# mm=ra[['days_present','rating','days']].mean()
# lh=ra[
#     (ra['days'] > mm['days']) &
#     (ra['days_present'] < mm['days_present']) &
#     (ra['rating'] < mm['rating'])
# ]
# print(lh[['employee_id','days_present','rating','days']])
# print('------------------------------------------------------')


print('\n Trend / Visualization Questions \n'.upper())


# print('Salary vs Rating scatter plot pattern\n')
sp=pd.merge(a,d,on='employee_id')
plt.subplot(2,3,2)
x=sp['salary']
y=sp['rating']
plt.scatter(x,y,color='purple',edgecolor='black')
plt.title('Salary vs Rating'.upper())
plt.xlabel('Salary')
plt.ylabel('Rating')

# print('Bonus vs Projects completed chart\n')
plt.subplot(2,3,1)
x=sp['projects_completed']
y=sp['bonus']
plt.barh(x,y,color='red')
plt.title('Bonus vs Projects Completed'.upper())
plt.xlabel('Projects Completed')
plt.ylabel('Bonus')

# print('Attendance distribution histogram\n')
plt.subplot(2,3,3)
ea = pd.merge(a,c,on='employee_id')
plt.hist(ea['days_present'],bins=5,edgecolor='black')
plt.title('Attendance Distribution'.upper())
plt.xlabel('Days Present')
plt.ylabel('Number of Employees')

# print('Department-wise salary comparison bar chart\n')
plt.subplot(2,3,4)
ds=pd.merge(a,b,on='department_id')
plt.bar(ds['department_name'],ds['salary'],color='orange')
plt.title('Salary vs Department'.upper())
plt.ylabel('Salary')
plt.xlabel('Department')

# print('Leave type distribution\n')
plt.subplot(2,3,5)
lt = e.groupby('leave_type')['employee_id'].count()
plt.pie(
    lt.values,
    labels=lt.index,
    autopct='%1.1f%%',
    startangle=90
)
plt.title('Leave Type Distribution'.upper())

# print('How do employee performance ratings differ\n')
plt.subplot(2,3,6)
ta = pd.merge(a,d,on='employee_id')
plt.plot(ta['employee_id'],ta['rating'],color='green')
plt.title('Rating vs Employee'.upper())
plt.xlabel('Employee ID')
plt.ylabel('Rating')
plt.show()
