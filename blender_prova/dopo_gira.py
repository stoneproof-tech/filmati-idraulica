
import sys; A=sys.argv[1:]; sys.argv=['gira.py']; g=globals(); exec(compile(open('/home/claude/corso/blender_prova/gira.py').read().split("if __name__=='__main__':")[0],'gira.py','exec'),g); exec(compile(open(QUI+'dopo.py').read(),'dopo.py','exec'),g)
if A[0]=='prova': prova(A[1],[int(x) for x in A[2].split(',')],int(A[3]) if len(A)>3 else 640,int(A[4]) if len(A)>4 else 8)
else: [gira(x) for x in A]
