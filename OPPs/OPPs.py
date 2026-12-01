
class Database:
    name = ''
    lst= ['hi',1, 4.5]
    def getdata(self,dbname):
        print('this is '+ dbname)

    def putdata(self,dbname):
        print('inserting data to ' + dbname)

mysql = Database()
mysql.getdata('mysql')
mysql.putdata('mysql')



oracle = Database()
oracle.getdata("oracle")
oracle.putdata("oracle")