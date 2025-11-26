import queue

NUM = 0
ADD_OP = 1
SUB_OP = 2
MULT_OP = 3
DIV_OP = 4
UNKNOWN = 99
EOP =100


class SyntaxAnalyzer:
    def __init__(self):
        self.charClass = 0
        self.lexemes = [] #lexeme 담을 list
        self.tokens = [] #token 담을 list
        self.enter = [] # 입력받은 문자열을 저장해둘 list
        self.idx = 0 # 입력받은 문자열 list 순회를 위한 idx     
           
    def lexer(self,enter):
        self.enter = list(enter) # main 에서 입력받은 문자열 저장
        while (self.idx < len(self.enter)): #문자열 끝까지
            self.getchar() #문자열 받아서
            self.lex() #lex 함수 돌리기
        self.lexemes.append('$') # 끝났을 때 $ 추가
        self.tokens.append("$")
        return self.lexemes,self.tokens
        
    def getchar(self):
        # 문자 하나를 받아서 charClass 및 token 결정
        if self.idx < len(self.enter):
            if self.enter[self.idx].isdigit(): 
                self.charClass=NUM
            elif self.enter[self.idx] == '+':
                self.charClass = ADD_OP
                self.token = "+"
            elif self.enter[self.idx] == '-':
                self.charClass = SUB_OP
                self.token = "-"
            elif self.enter[self.idx] == '*':
                self.charClass = MULT_OP
                self.token = "*"
            elif self.enter[self.idx] == '/':
                self.charClass = DIV_OP
                self.token = "/"
            else : 
                self.charClass = UNKNOWN
        else :
            self.charClass = EOP
        # 그 다음 문자열을 받기 위해 idx 증가
        self.idx += 1

    def lex(self):
        
        if self.charClass == NUM: # 받은 문자열이 NUM인 경우, NUM 전체를 하나의 lexeme 으로 받아와야함
            num = self.enter[self.idx-1] # 이전에 받아온 NUM 문자 하나를 num 에 넣기
            self.getchar() # 그 다음 문자열 받아와서
            while(self.charClass == NUM): #NUM 일때까지
                num += self.enter[self.idx-1] #num 에 계속 추가 (이때 getchar 마지막에서 index 를 늘려주므로 받아온 값은 idx-1 로 접근해야함)
                self.getchar()
            self.addchar(int(num)) #lexemes 에 받은 num 전체를 하나의 lexeme 으로 저장
            self.tokens.append("N") # 토큰 N으로 저장
            self.idx += -1 # index 하나 줄여주기
            return 
        
        # 연산자인 경우 하나를 받아서 lexemes 및 tokens 에 추가
        if self.charClass == ADD_OP:
            self.addchar('+')
            self.tokens.append('+')

        if self.charClass == SUB_OP:
            self.addchar('-')
            self.tokens.append('-')
            
        if self.charClass == MULT_OP:
            self.addchar('*')
            self.tokens.append('*')
    
        if self.charClass == DIV_OP:
            self.addchar('/')
            self.tokens.append('/')
        
    #lexemes 배열에 받은 문자열 추가
    def addchar(self,exp):
        self.lexemes.append(exp)
    
    
    def parser(self,syntax):
        
        print("prob3")
        print("Start !!") #3번 문제 
        
        
        #2번 문제
        stack = []
        idx = 0
        state = 0
        lexeme = syntax[0]
        token = syntax[1]
        action = None
        number = []
        
        stack_trace = []
        input_trace = []
        action_trace = []
        
        #3번 문제
        global index # 토큰 리스트 순회를 위한 index 
        global final # 연산결과를 위한 리스트
        index = 0
        final = []
        
        def E(): #E->TE'
            global index
            print("enter E")
            T()
            Eprime()
            print("exit E")
            
        def Eprime(): #E'->+TE'|-TE'|epsilon
            global index
            print("enter E'")
            if token[index] not in ['+','-'] :
                print("epsilon")
                
            elif token[index] == '+':
                index += 1
                T()
                op2 = final.pop() #연산결과에 맞추어서 연산 후 final 리스트에 연산결과 추가
                op1 = final.pop()
                final.append(op1+op2)
                Eprime()

            elif token[index] == '-':
                index += 1
                T()
                op2 = final.pop()
                op1 = final.pop()
                final.append(op1-op2)
                Eprime()

         
            print("exit E'")
            
        def T(): #T->NT'
            global index
            print("enter T")
            N()
            Tprime()
            print("exit T")
            
        def Tprime():#T'->*NT'|/NT'|epsilon
            print("enter T'")
            global index
            if token[index] not in ['*','/'] :
                print("epsilon")
                
            elif token[index] =='*':
                index +=1 #다음 토큰 불러서 넘겨주기
                N()
                op2 = final.pop()
                op1 = final.pop()
                final.append(op1*op2)             
                Tprime()


            elif token[index] =='/':             
                index +=1
                N()
                op2 = final.pop()
                op1 = final.pop()
                final.append(op1/op2)  
                Tprime() 
                
            print("exit T'")
            
        def N():
            global index
            if token[index]=="N":
                final.append(lexeme[index])#N에 해당하는 숫자를 final 리스트에 추가             
                index += 1 #N을 받았으면 다음 토큰


        #먼저 E 로부터 시작
        E()  
        print("prob3 Result :",final)          
           
        #2번 문제    
        print("prob2")  
        print("Tracing Start!")
        
        
        #goto를 결졍해주는 함수
        def goto(tmp,term):
            if term == 'E':
                if tmp =='0':
                    stack.append('1') #goto(0,E) -> state 1
            elif term == 'T':
                if tmp == '0':
                    stack.append('2')
                    
                elif tmp == '3':
                    stack.append('5')
                    
                elif tmp == '4':
                    stack.append('6')
        
        #shift 함수
        def fun_shift(state, input, shift):
            stack.append(state) #전에 현재 state 를 pop했기 때문에 다시 stack 에 넣어주고 
            stack.append(input) #input 을 stack 에 추가해주고
            stack.append(shift)  #shift 될 state를 추가해줌
        
        #reduce 함수
        def fun_reduce(red_num):
            if red_num == '1' : # E->E+T
                reduce = 'E'
                stack.pop() #T pop
                stack.pop() # state pop
                stack.pop() # + pop
                stack.pop() # state pop
                stack.pop() # E pop
                #현재 계산해야하는 reduce 이므로              
                op2 = number.pop() #피연산자 2번 
                op1 = number.pop() #피연산자 1번
                number.append(op1 + op2) #number list 에 결과값 추가

                
            elif red_num == '2': # E->E-T
                reduce = 'E'
                stack.pop()  
                stack.pop() 
                stack.pop() 
                stack.pop()
                stack.pop()            
                op2 = number.pop()
                op1 = number.pop()
                number.append(op1 - op2) 
                
            elif red_num =='3': # E->T
                reduce = 'E'
                stack.pop() #T

            elif red_num =='4': #T->T*N T->T/N
                reduce = 'T'
                stack.pop() #N
                stack.pop()
                stack.pop()
                stack.pop()
                stack.pop() #* or /
                op2 = number.pop()
                op1 = number.pop()
                number.append(op1 * op2)
                 
            elif red_num == '5':
                reduce = 'T'
                stack.pop() #N
                stack.pop()
                stack.pop()
                stack.pop()
                stack.pop() #* or /
                op2 = number.pop()
                op1 = number.pop()
                number.append(op1 / op2)
                 
            elif red_num == '6':
                reduce = 'T'
                stack.pop() # N //T->N

            tmp = stack.pop() #추가될 input 이전의 state 값 저장
            stack.append(tmp) #다시 state 값 스택에 추가
            stack.append(reduce) #reduce 된 내용 추가
            goto(tmp,reduce) #goto 결정 (goto 함수에서 state 추가해줌)

            return tmp, reduce #action 출력을 위해 goto 내용 return
                    
                    
        # 포맷 맞추어 출력
        def print_table(stack_trace, input_trace, action_trace):
            max_step_width = len(str(len(stack_trace)))  
            max_stack_width = max(len(str(stack)) for stack in stack_trace)  
            max_input_width = max(len(str(input)) for input in input_trace)  
            max_action_width = max(len(str(input)) for input in action_trace)+10  

            print("| Step |" + " Stack".ljust(max_stack_width+1) + " |" + " Input".ljust(max_input_width+1) + " |" +   "Action".ljust(max_action_width)+"|")
            print("|" + "-" * (max_step_width*6) + "|" + "-" * (max_stack_width + 2) + "|" + "-" * (max_input_width +2) + "|" +"-" *(max_action_width) +"|")
            for i in range(len(stack_trace)-1):
                step = str(i).rjust(max_step_width)
                stack = str(stack_trace[i]).ljust(max_stack_width)
                input_data = str(input_trace[i]).ljust(max_input_width)
                if i < len(action_trace):
                    action = str(action_trace[i]).ljust(max_action_width-2)

                print(f"| {step}    | {stack} | {input_data} | {action} |")


        # 2번 syntax analysis 시작
                           
        stack.append("0") #stack 에 0 넣고 시작
                 
        while len(stack)>=0 : #스택이 빌때까지
            #출력을 위해 저장해두기
            stack_trace.append(stack[:])  
            input_trace.append(token[idx:]) #input token 은 현재 idx 부터 출력
            state = stack.pop()
            
            input = token[idx] #token 의 맨 앞을 받아옴 (idx를 이용하여 맨 앞을 받아오는 것)

            #table 작성
            if ((state == '0') and input == "N") :
                number.append(lexeme[idx]) # N 을 stack 에 추가할때 향후 result 계산을 위해 해당 숫자를 number list 에 추가
                action = "Shift 11"
                shift = '11'
                fun_shift(state,input,shift)
                idx += 1 #shift 하면 token 맨 앞이 stack 에 들어가므로 idx 를 늘려줘서 token의 맨 앞을 변경해줌
                
            elif state == '1':
                if input == '+':
                    action = "Shift 3"
                    shift = '3'
                elif input == '-':
                    action = "Shift 4"
                    shift = '4'
        
                elif input == '$': #1,$ -> 끝
                    action = "ACCEPT"
                    stack_trace.append(stack[:])
                    input_trace.append(token[idx:])
                    action_trace.append(action)  #출력을 위해 추가
                    print_table(stack_trace, input_trace, action_trace) #끝날때 출력 함수 호출

                    return number #result 값인 number 반환
                 
                fun_shift(state,input,shift)
                idx += 1
            elif state == '2':
                if input in ['+','-','$'] :
                    tmp,reduce = fun_reduce('3')
                    action = "Reduce 3 (Goto[" + tmp+", " + reduce+"])"
     
                elif input == '*' :
                    action = "Shift 7"
                    shift = '7'
                    fun_shift(state,input,shift)
                    idx += 1

                elif input == '/':
                    action = "Shift 8"
                    shift = '8'
                    fun_shift(state,input,shift)
                    idx += 1

            elif state == '3' or state == '4':
                if input == 'N':
                    number.append(lexeme[idx])
                    action = "Shift 11"
                    shift = '11'
                fun_shift(state,input,shift)
                idx += 1

            elif state == '5':
                if input in ['+','-','$'] :
                    tmp,reduce = fun_reduce('1')
                    action = "Reduce 1 (Goto[" + tmp+", " + reduce+"])"
                elif input == '*':
                    action = "Shift 7"
                    shift = '7'
                    fun_shift(state,input,shift)
                    idx += 1
                elif input == '/':
                    action = "Shift 8"
                    shift = '8'
                    fun_shift(state,input,shift)
                    idx += 1

            elif state == '6':
                if input in ['+','-','$']:
                    tmp,reduce = fun_reduce('2')
                    action = "Reduce 2 (Goto[" + tmp+", " + reduce+"])"
                elif input == '*':
                    action = "Shift 7"
                    shift = '7'
                    fun_shift(state,input,shift)
                    idx += 1
                elif input == '/':
                    action = "Shift 8"
                    shift = '8'
                    fun_shift(state,input,shift)
                    idx += 1

            elif state == '7' and input == 'N':
                number.append(lexeme[idx])
                action = "Shift 9"
                shift = '9'
                fun_shift(state,input,shift)
                idx += 1

            elif state == '8' and input == 'N':
                number.append(lexeme[idx])
                action = "Shift 10"
                shift = '10'
                fun_shift(state,input,shift)
                idx += 1

            elif state == '9':
                if input in ['+', '-', '*', '/', '$'] :
                    tmp,reduce = fun_reduce('4')
                    action = "Reduce 4 (Goto[" + tmp+", " + reduce+"])"
            elif state == '10':
                if input in ['+', '-', '*', '/', '$'] :
                    tmp,reduce = fun_reduce('5')
                    action = "Reduce 5 (Goto[" + tmp+", " + reduce+"])"
                    
            elif state == '11':
                if input in ['+', '-', '*', '/', '$']:
                    tmp,reduce = fun_reduce('6')
                    action = "Reduce 6 (Goto[" + tmp+", " + reduce+"])"
            if action:        
                action_trace.append(action) #출력을 위해 action 추가


def main():
    S=SyntaxAnalyzer()
    lexemes, tokens = S.lexer("100-12/12")
    print("Lexemes:",str(lexemes))
    print("Tokens:",str(tokens))
    result = S.parser((lexemes,tokens))
    print("prob2 Result :",str(result))

if __name__ == "__main__":
    main()    