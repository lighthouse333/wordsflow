from manim import *
import json
from pathlib import Path

path=Path(__file__).with_name("merged_output.json")
with open(path, "r", encoding="utf-8") as f:
    data = json.load(f)

class FullVedio(MovingCameraScene):
    def construct(self):
        #添加水印
        logo=Text("lighthouse333制作",font="Microsoft YaHei",font_size=24,color=GREY)
        declaration=Text(f"声明：转载自“向前的赵” ",font="Microsoft YaHei",font_size=24,color=GREY)
        mark=VGroup(logo,declaration)
        mark.arrange(DOWN,aligned_edge=RIGHT,buff=0.1)
        mark.set_z_index(100)
        ##水印函数
        def pin(mob):
            frame=self.camera.frame
            mob.width=frame.width*0.18
            corner=frame.get_corner(DR)
            pos=corner+LEFT*frame.width*0.025+frame.height*0.04
            mob.move_to(pos,aligned_edge=DR)

        mark.add_updater(pin,call_updater=True)
        self.add(mark)

        group = VGroup()
        self.add(group)
        items=data

        self.add_sound(str(path.with_name("audio.mp3")))

        #裁剪音频
        writer=self.renderer.file_writer

        if len(items)<len(data):
            writer.audio_segment=writer.audio_segment[
                :round(items[-1]["end"]*1000)
            ]

                
        for i,item in enumerate(items):
            #音画同步函数
            delay=item["start"]-self.time
            if delay>0:
                self.wait(delay)
            duration=min(
                0.4,
                max(1/config.frame_rate,item["end"]-self.time)
            )

            text = Text(
                item["text"],
                font="Microsoft YaHei",
                font_size=48,
                color=WHITE,
                t2c={
                    "6月13号": YELLOW,
                    "星期天": BLUE,
                    "艹": RED,
                    "妈":RED,
                    "信号处理": YELLOW,
                    "没看": RED,
                    "数字电路": BLUE,
                    "时序逻辑": ORANGE,
                    "热带风味": GREEN,
                    "冰红茶": GREEN
                }
            )
            index=i % 6
            action=[]
            if index == 0:
                group.remove(*group.submobjects)
                text.move_to(LEFT*1.5,aligned_edge=DL)
            elif index == 1:
                text.next_to(group,DOWN,aligned_edge=LEFT)
            else:
                axis=group.get_corner(DL)
                corner=LEFT*1.5+DOWN

                text.next_to(corner+UP*0.5,RIGHT)
                action.append(group.animate
                          .rotate(PI / 2,about_point=axis)
                          .scale(0.8,about_point=axis)
                          .move_to(corner,aligned_edge=DR))


            frame=self.camera.frame
            target_width=max(6,text.width*1.8)

            self.play(
                *action,
                FadeIn(text,shift=UP*0.3,scale=0.8),
                frame.animate
                .move_to(text)
                .set(width=target_width),
                run_time=duration
            )
           
            self.remove(text)
            group.add(text)

            tail=writer.audio_segment.duration_seconds-self.time
        if tail>0:
            self.wait(tail)

            

     
