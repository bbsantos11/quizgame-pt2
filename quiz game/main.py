import pgzrun

WIDTH=800
HEIGHT=500


#welcome box
welcome_box=Rect(0,0,800,50)
welcome_box.move_ip(0,40)

#question boxes
question=Rect(0,0,550,150)
question.move_ip(10,100)

# time box
timer_box=Rect(0,0,150,150)
timer_box.move_ip(600,100)

#skip_box
skip_box=Rect(0,0,150,200)
skip_box.move_ip(600,250)

#answer 
ans1=Rect(0,0,200,90)
ans1.move_ip(30,250)

ans2=Rect(0,0,200,90)
ans2.move_ip(300,250)

ans3=Rect(0,0,200,90)
ans3.move_ip(30,350)

ans4=Rect(0,0,200,90)
ans4.move_ip(300,350)

answer_boxes=[ans1,ans2,ans3,ans4]


def draw():
	screen.draw.filled_rect(welcome_box,"white")
	screen.draw.filled_rect(question,"blue")
	screen.draw.filled_rect(timer_box,"yellow")
	screen.draw.filled_rect(skip_box,"green")
	
	for answers in answer_boxes:
		screen.draw.filled_rect(answers,"orange")

	screen.draw.textbox(
		"Skip", skip_box, color="white", angle=-90
	)

pgzrun.go()