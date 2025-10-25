import pandas as pd
import matplotlib.pyplot as plt
years=[2016,2017,2018,2019,2020,2021,2022,2023,2024,2025]
company=['Titan','Casio','Citizen','Seiko','Fossil']
sales_of_2016=[1.26,2.92,2.40,2.37,3.04]
sales_of_2017=[1.47,2.98,2.01,2.46,2.78]
sales_of_2018=[1.60,2.83,2.10,2.27,2.54]
sales_of_2019=[1.45,2.68,2.10,2.15,2.22]
sales_of_2020=[1.26,2.58,1.70,1.84,1.61]
sales_of_2021=[2.50,2.14,1.30,1.85,1.87]
sales_of_2022=[3.40,2.24,1.80,1.97,1.68]
sales_of_2023=[4.80,1.95,1.90,2.22,1.41]
sales_of_2024=[6.00,1.85,2.00,2.03,1.15]
sales_of_2025=[7.30,1.73,2.10,2.05,1.08]
DF=pd.DataFrame([sales_of_2016,sales_of_2017,sales_of_2018,sales_of_2019,sales_of_2020,sales_of_2021,
                      sales_of_2022,sales_of_2023,sales_of_2024,sales_of_2025],years,company)
print('The Net Sales Of Some Popular Watch companies For Past 10 Years in Billion USD:-')
print(DF)
DF.to_csv('Sales.csv',sep=',')

x=[2016,2017,2018,2019,2020,2021,2022,2023,2024,2025]
y1=[1.26,1.47,1.60,1.45,1.26,2.50,3.40,4.80,6.00,7.30]
y2=[2.92,2.98,2.83,2.68,2.58,2.14,2.24,1.95,1.85,1.73]
y3=[2.40,2.01,2.10,2.10,1.70,1.30,1.80,1.90,2.00,2.10]
y4=[2.37,2.46,2.27,2.15,1.84,1.85,1.97,2.22,2.03,2.05]
y5=[3.04,2.78,2.54,2.22,1.61,1.87,1.68,1.41,1.15,1.08]
plt.xticks(x,[2016,2017,2018,2019,2020,2021,2022,2023,2024,2025])
plt.plot(x,y1,color='crimson',label='Titan',marker='h',ms=2,lw=1)
plt.plot(x,y2,color='lightseagreen',label='Casio',marker='d',ms=2,lw=1)
plt.plot(x,y3,color='deepskyblue',label='Citizen',marker='D',ms=2,lw=1)
plt.plot(x,y4,color='coral',label='Seiko',marker='s',ms=2,lw=1)
plt.plot(x,y5,color='mediumslateblue',label='Fossil',marker='H',ms=2,lw=1)
plt.xlabel('Years')
plt.ylabel('Net Revenue(in Billions USD)')
plt.title('The Net Sales Of Some Popular Watch companies For Past 10 Years ')
plt.legend()
plt.show()

