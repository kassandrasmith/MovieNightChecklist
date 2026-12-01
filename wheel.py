import math
import random

class PWIF:
    def __init__(self, filename):
        self.filename = filename

        slices = []
        slice_weights = []
        with open(self.filename, "r") as file:
            for line in file:
                name, weight = line.rsplit(',', maxsplit=1)
                slices.append(name)
                slice_weights.append(int(weight))
        self.slices = slices
        self.weights = slice_weights


    def write_list_to_file(self):
        with open(self.filename, "w") as file:
            for i in range(len(self.slices)):
                file.write(self.slices[i] + ',' + str(self.weights[i]) + "\n")

    def increment_weights(self):
        for i in range(len(self.weights)):
            if self.weights[i] > 5:
                self.weights[i] += 1
        #return arr


class Wheel:
    def __init__(self, canvas, slices, weights, filename):
        self.canvas = canvas
        self.slices = slices
        self.weights = weights
        self.slice_colors = ['#EE7EA0', '#FF9797', '#D20000', '#FD5E00', '#FFA07A', '#FFCC80', '#EEB649', '#F7CE15', '#BCC07B', '#C1DB9E', '#669E63', '#007D75', '#ADD2CA', '#D5EDf8', '#ABCDDE', '#B5BEF5', '#CDBDEB', '#F6E7FF', '#B00B69']
        self.filename = filename
        self.winner = ""
        self.angle = 0
        self.random = random.randint(0, 15)
        self.color = '#EE7EA0'

    def draw(self, rotation_angle):
        self.canvas.delete("all")
        winner = ""
        total_weight = sum(self.weights)
        #print(total_weight)
        angle_per_weight = 360 / total_weight
        start_angle = rotation_angle
        color_count = len(self.slice_colors)

        if (len(self.slices) > 1):
            for i, weight in enumerate(self.weights):
                end_angle = start_angle + (weight * angle_per_weight)
                fill_color = self.slice_colors[i % color_count - 1]
                self.canvas.create_arc(0, 500, 500, 0, start=start_angle, extent=(end_angle - start_angle), fill=fill_color, outline=fill_color, width=2)
                start_angle = end_angle
        else:
            fill_color = self.slice_colors[0]
            self.canvas.create_arc(0, 500, 500, 0, start=0, extent=359.9, fill=fill_color, outline=fill_color, width=2)


        start_angle = rotation_angle
        for i, weight in enumerate(self.weights):
            end_angle = start_angle + (weight * angle_per_weight)
            mid_angle = (start_angle + end_angle) / 2

            start_unit_circle = start_angle % 360
            end_unit_circle = end_angle % 360

            if start_unit_circle == end_unit_circle:
                start_unit_circle = 360
                end_unit_circle = 1


            label_y = 250 + 125 * math.cos(math.radians(mid_angle + 90))
            label_x = 250 + 125 * math.sin(math.radians(mid_angle + 90))

            self.canvas.create_text(label_x, label_y, text=f'{self.slices[i] + " " + str(self.weights[i])}', fill='#000042', font=('Roboto', 10, 'normal'), angle=mid_angle)
            start_angle = end_angle
            if (start_unit_circle > 270) and (end_unit_circle < 90): #start and end?
                winner = self.slices[i]

        self.canvas.create_line(260, 250, 290, 250, fill='black', width=2, arrow='last')
        self.canvas.create_oval(240, 240, 260, 260, fill=self.color)
        return winner

    def spin(self):
        total_weight = sum(self.weights)
        #print(f"{total_weight=}") #DEBUG

        frame_count = 60 #random.randint(120,400)
        #print(f"{frame_count=}") #DEBUG (keep frame rate at 60)
        spin_angle = self.angle
        total_spin = random.randint(720, 2880)
        print(f"{total_spin=}") #DEBUG
        rotation_duration = total_spin #random.randint(1000, 3000) 2x?
        #print(f"{rotation_duration=}") #DEBUG

        def animate_spin(frame):

            rotation_angle = ((spin_angle + (frame / frame_count) * total_spin) % (360))
            winner = self.draw(rotation_angle)
            self.winner = winner
            #print(str(frame) +'out of' + str(frame_count)) #debug

            if frame < frame_count:
                self.canvas.after(rotation_duration // frame_count, animate_spin, frame + 1)
            elif frame == frame_count:
                self.canvas.create_rectangle(500, 500, 0, 460, fill='#bfd7ed')
                self.canvas.create_text(250, 480, text=winner, font=('Roboto', 14, 'bold'), fill='#000042', activefill='#0074b7')

        animate_spin(0)

    def increment_weights(self, min, max):
        for i in range(len(self.weights)):
            if min < self.weights[i] & self.weights < max:
                self.weights[i] += 1
        #return arr


    def on_spin_button_click(self):
        self.spin()
