import pygame

pygame.init()

font = pygame.font.Font(None,36)
width = 600
height = 400
cal_h = height - 40
cal_w = width - 40


screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("My Pygame Window")

but_value = ""
expression = list()
operation  = ""




running = True

a = 0
b = 0
c = 0
current_ans = 0


result_shown = False

# implemnation stated
def draw_calculator():
    x = 20 
    y = 20 
    cal_w = width - 40
    cal_y = height - 40

    pygame.draw.rect(screen,(45,45,45),(x,y,cal_w,cal_y),border_radius=12)
    



def check_integer(c):
    if c.is_integer():
        c = int(c)
    else:
        pass
    return c    

def calculator_check(operator):
    global c

    if operator == "+":
        c = a+b
        
        

    elif operator == "-":
        c = a - b
        

    elif operator == "*":
        c = a * b
        

    elif operator == "/":
        try:
            c = a / b
            

        except ZeroDivisionError:
            return "error"
            
    elif operator == "**":
        c = a**b

    c = check_integer(c)
    return c

def draw_display(but_value):
    x = 20 + 20
    y = 20 + 20
    dis_w = cal_w - 40
    dis_h = cal_h * 0.20

    padding = 15

    pygame.draw.rect(screen,(0,0,0),(x,y,dis_w,dis_h),border_radius=12)
    text_surface = font.render(but_value,True,(255,255,255))
    text_rect = text_surface.get_rect(
        right=x + dis_w - padding,
        centery=y + dis_h // 2
    )

    screen.blit(text_surface,text_rect)



def draw_button():
    gap = 10
    display_height = cal_h * 0.20
    but_area_het = cal_h - display_height - 60
    total_gap = 10 * 4

    available_height = but_area_het - total_gap
    but_het = available_height/5

    available_width = (cal_w - 40) - (gap * 3)
    but_wid = available_width / 4

    wide_but_wid = (but_wid * 2) + gap

    

    start_x = 20 + 20
    start_y = 20 + display_height + 20 + 20


    but_lst = [
        ['1','2','3','+'],
        ['4','5','6','-'],
        ['7','8','9','*'],
        ['.','0','=','/'],
        ['c','ac']
        ]

    for row in range(5):

        if row == 4:
            y = start_y + 4 * (but_het + gap)

            # C button
            x = start_x
            pygame.draw.rect(screen, (255,165,0),
                             (x, y, wide_but_wid, but_het),
                             border_radius=12)

            text_surface = font.render("C", True, (255,255,255))
            text_rect = text_surface.get_rect(
                center=(x + wide_but_wid/2, y + but_het/2)
            )
            screen.blit(text_surface, text_rect)

            # AC button
            x = start_x + 2 * (but_wid + gap)
            pygame.draw.rect(screen, (255,165,0),
                             (x, y, wide_but_wid, but_het),
                             border_radius=12)

            text_surface = font.render("AC", True, (255,255,255))
            text_rect = text_surface.get_rect(
                center=(x + wide_but_wid/2, y + but_het/2)
            )
            screen.blit(text_surface, text_rect)

        else:
            for col in range(4):

                x = start_x + col * (but_wid + gap)
                y = start_y + row * (but_het + gap)

                pygame.draw.rect(screen, (255,165,0),
                                 (x, y, but_wid, but_het),
                                 border_radius=12)

                text_surface = font.render(
                    but_lst[row][col], True, (255,255,255)
                )

                text_rect = text_surface.get_rect(
                    center=(x + but_wid/2, y + but_het/2)
                )

                screen.blit(text_surface, text_rect)
        
        
        
        

            
def check_button(mouse_x,mouse_y):
    gap = 10

    but_area_het = cal_h - (cal_h * 0.20) - 60
    available_height = but_area_het - (gap * 4)
    but_het = available_height / 5

    available_width = (cal_w - 40) - (gap * 3)
    but_wid = available_width / 4

    start_x = 40
    start_y = 40 + (cal_h * 0.20) + 20

    wide_but_wid = (but_wid * 2) + gap

    but_lst = [
        ['1','2','3','+'],
        ['4','5','6','-'],
        ['7','8','9','*'],
        ['.','0','=','/'],
        ['c','ac']
    ]

    for row in range(5):
        y = start_y + row * (but_het + gap)

        if row == 4:
            # C button
            x = start_x
            but_rec = pygame.Rect(x, y, wide_but_wid, but_het)

            if but_rec.collidepoint(mouse_x, mouse_y):
                return "c"

            # AC button
            x = start_x + 2 * (but_wid + gap)
            but_rec = pygame.Rect(x, y, wide_but_wid, but_het)

            if but_rec.collidepoint(mouse_x, mouse_y):
                return "ac"

        else:
            for col in range(4):
                x = start_x + col * (but_wid + gap)

                but_rec = pygame.Rect(x, y, but_wid, but_het)

                if but_rec.collidepoint(mouse_x, mouse_y):
                    return but_lst[row][col]

    return None

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_x , mouse_y = pygame.mouse.get_pos()

            clicked_but = check_button(mouse_x,mouse_y)

            if clicked_but is not None:

                if clicked_but != "=":
                    if clicked_but in "0123456789":

                        if result_shown == True or but_value == "error":
                            but_value = "" 
                            result_shown = False
                            
                        but_value += clicked_but

                    elif clicked_but == ".":
                        if result_shown == True or but_value == "error":
                            but_value = "" 
                            result_shown = False
                        if but_value.count(".") < 1:    
                            but_value += clicked_but
                        

                    elif clicked_but == "c":
                         but_value = "" 
                         

                    elif clicked_but == "ac":
                        but_value = ""
                        expression.clear()   
                        result_shown = False   
                    else:

                        

                        
                        expression.append(but_value) 


                        expression.append(clicked_but)  # this value value will always need to operator at this moment
                        but_value = ""

                else:

                    
                  
                    expression.append(but_value) # it appends the last no after click "="

                    

                    for i in range(len(expression)):

                        
                        if  i+2 < len(expression):

                            if expression[i] == "*" and expression[i+1] == "" and expression[i+2] == "*":
                                expression[i] = expression[i] + expression[i+2]
                                del expression[i+1] 
                                del expression[i+1]


                            if expression[i] in "+-/*" and expression[i+2] in "-+/" and expression[i+1]=="": 
                                but_value = "error"
                                break

                            # separte loops for bodmas

                         
                    opr = 1
                    
                    while( opr < len(expression) ):
                            if expression[opr] == "**":
                                operation = expression[opr]
                                new_in = -2
                                while(new_in >= -len(expression)):

                                    if expression[new_in] == "**":
                                        a = float(expression[new_in-1])
                                        if expression[new_in+1] == "":
                                            b = 0
                                        else:
                                            b = float(expression[new_in+1])
                                        current_ans = str(calculator_check(operation))
                                        expression[new_in] = current_ans
                                        del expression[new_in-1]    
                                        del expression[new_in+1]

                                    else:

                                        new_in += -2  

                            else:
                                opr += 2             
                    opr = 1                     
                    while(opr < len(expression)):
                            if expression[opr] in "/*":
                                operation = expression[opr] 
                                a = float(expression[opr-1]) 
                                if opr+1 < len(expression):
                                    if expression[opr+1] =="":
                                      b = 0
                                    else:
                                      b = float(expression[opr+1]) 

                                current_ans = str(calculator_check(operation))
                                expression[opr] = current_ans
                                del expression[opr+1]
                                del expression[opr-1]  
                                opr = 1  
                            else:
                                opr += 2 

                            

                    opr = 1
                    while( opr < len(expression)):
                            if expression[opr] in "+-":
                                operation = expression[opr]
                                a = float(expression[opr-1]) 
                                if opr+1 < len(expression):
                                    if expression[opr+1] =="":
                                        b = 0
                                    else:
                                        b = float(expression[opr+1]) 
                                current_ans = str(calculator_check(operation))
                                expression[opr] = current_ans
                                del expression[opr+1]
                                del expression[opr-1]
                                opr = 1
                            else:
                                opr += 2    
                              
                        
        
                        
                    but_value = "".join(expression)
                    result_shown = True    
                    expression.clear()# clear list for new calculation
                    



            
            
            
            

    screen.fill((0, 0, 0))  # light gray background

    draw_calculator()

    draw_button()

    if but_value !=  "=":
         draw_display("".join(expression)+but_value) 
    
    
    pygame.display.flip()

pygame.quit()
