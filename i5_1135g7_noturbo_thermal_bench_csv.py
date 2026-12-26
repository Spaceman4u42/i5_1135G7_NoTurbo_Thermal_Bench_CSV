def main():
 import os,json
 print(json.dumps(dict(tool='i5_1135G7_NoTurbo_Thermal_Bench_CSV',load=os.getloadavg())))
if __name__=="__main__": main()
