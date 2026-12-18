import pygame

pygame.init()

font = pygame.font.Font(None,36)
width = 600
height = 400

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("My Pygame Window")

but_value = ""
expression = list()


running = True

a = 0
b = 0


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
            


    c = check_integer(c)
    return c

def draw_display(but_value):
    x = 40
    y = 40
    dis_w = width - 80
    dis_h = 65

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
    but_wid = 110
    but_het = 50

    but_lst = [
        ['1','2','3','+'],
        ['4','5','6','-'],
        ['7','8','9','*'],
        ['c','0','=','/']
        ]

    x = 40
    y  = 130

    xe = 150
    ye = 180 

    for row in range(4):
        for col in range(4):


            pygame.draw.rect(screen,(255,165,0),(x,y,but_wid,but_het),border_radius=12)

            
                
            text_surface = font.render(but_lst[row][col],True,(255,255,255))
            text_rect = text_surface.get_rect(center=(x+but_wid/2,y+but_het/2))
            screen.blit(text_surface,text_rect)

             


            x = xe + gap # updating x position 
            xe = x + but_wid

                
       # row changed
        x = 40
        xe = x + but_wid
        y = ye + gap 
        ye = ye + but_het + gap

            
def check_button(mouse_x,mouse_y):
    gap = 10
    but_wid = 110
    but_het = 50

    x = 40
    y  = 130

    xe = 150
    ye = 180

    but_lst = [
        ['1','2','3','+'],
        ['4','5','6','-'],
        ['7','8','9','*'],
        ['c','0','=','/']
    ]

    for row in range(4):
        for col in range(4):

            
            but_rec = pygame.Rect(x,y,but_wid,but_het)
            if but_rec.collidepoint(mouse_x,mouse_y):
                return but_lst[row][col]

            


                pass

            x = xe + gap
            xe = x + but_wid

        x = 40
        xe = x + but_wid
        y = ye + gap
        ye = ye + but_het + gap
 
    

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
                        
                    else:

                        
                        expression.append(but_value) 
                        
                     


                        expression.append(clicked_but)  # this value value will always need to operator at this moment
                        but_value = ""

                else:

                    result_shown = True
                  
                    expression.append(but_value) # it appends the last no after click "="

                    

                    for i in range(len(expression)):

                        

                        if  i+2 < len(expression):
                            if expression[i] in "+-/*" and expression[i+2] in "-+/": 

                                but_value = "error"
                                break
                                

                              

                        if expression[i] not in "+-*/":

                            a = float(expression[i])

                            if  i+2 < len(expression):

                                
                                if expression[i+2] == "":
                                    b = 0

                                
                                else:
                                    b = float(expression[i+2])
                                    
                            
                        else:
                            but_value = str(calculator_check(expression[i]))
                            
                        

                        
                    expression.clear()# clear list for new calculation
                    



            
            
            
            

    screen.fill((0, 0, 0))  # light gray background

    draw_calculator()

    draw_button()

    if but_value !=  "=":
         draw_display("".join(expression)+but_value) 
    
    
    pygame.display.flip()

pygame.quit()
