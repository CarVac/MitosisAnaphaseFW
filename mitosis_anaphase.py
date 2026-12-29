from build123d import *
from ocp_viewer import *

unit = 19*MM
hole_width = 14*MM
bottom_width = 15*MM
plate_thick = 1.4*MM

casewidth = 245*MM
casedepth = 165*MM
casethick = 27*MM
cornerchamfer = 40*MM
smallchamfer = 2*MM
tinychamfer = 0.8*MM

pcbwidth = 95*MM
pcbdepth = 25.5*MM
pcbthick = 1.27*MM

batterylength = 66*MM
batterywidth  = 36.2*MM #side wire exit
batterythick  = 10.5*MM #may expand?

bottomthick = 6*MM

topalign = [Align.CENTER, Align.CENTER, Align.MAX]
bottomalign = [Align.CENTER, Align.CENTER, Align.MIN]
corneralign = [Align.MIN, Align.MIN, Align.MAX]

#box
casetop = Box(casewidth, casedepth, casethick, align=[Align.CENTER, Align.CENTER, Align.MAX])
casetop = chamfer(casetop.edges().filter_by(Axis.Z), length=cornerchamfer)
casetop = fillet(casetop.edges().filter_by(Axis.Z), radius=cornerchamfer/3)
casetop = chamfer(casetop.edges().group_by(Axis.Z)[-1], length=smallchamfer)
casetop = chamfer(casetop.edges().group_by(Axis.Z)[0], length=tinychamfer)

#bottom lid
casebottom = Pos(0, 0, -casethick) * Box(casewidth, casedepth, bottomthick, align=[Align.CENTER, Align.CENTER, Align.MAX])
casebottom = chamfer(casebottom.edges().filter_by(Axis.Z), length=cornerchamfer)
casebottom = fillet(casebottom.edges().filter_by(Axis.Z), radius=cornerchamfer/3)
casebottom = chamfer(casebottom.edges().group_by(Axis.Z)[-1], length=tinychamfer)
casebottom = chamfer(casebottom.edges().group_by(Axis.Z)[0], length=smallchamfer)
#anti-warping slots in the bottom lid, 1.5mm deep
casebottom -= Pos(0, 0, -casethick) * Box(casewidth-12, 1, 3)
casebottom -= Pos(0, 30, -casethick) * Box(casewidth-12, 1, 3)
casebottom -= Pos(0, -30, -casethick) * Box(casewidth-12, 1, 3)
casebottom -= Pos(0, 60, -casethick) * Box(casewidth-52, 1, 3)
casebottom -= Pos(0, -60, -casethick) * Box(casewidth-52, 1, 3)
casebottom -= Pos(0, 0, -casethick) * Box(1, casedepth-12, 3)
casebottom -= Pos(30, 0, -casethick) * Box(1, casedepth-12, 3)
casebottom -= Pos(-30, 0, -casethick) * Box(1, casedepth-12, 3)
casebottom -= Pos(60, 0, -casethick) * Box(1, casedepth-12, 3)
casebottom -= Pos(-60, 0, -casethick) * Box(1, casedepth-12, 3)
casebottom -= Pos(90, 0, -casethick) * Box(1, casedepth-32, 3)
casebottom -= Pos(-90, 0, -casethick) * Box(1, casedepth-32, 3)
#battery alignment
casebottom += Pos(+batterywidth/2+1, 0, -casethick) * Box(2, batterylength, batterythick, align=[Align.CENTER, Align.CENTER, Align.MIN])
casebottom += Pos(-batterywidth/2-1, 0, -casethick) * Box(2, batterylength, batterythick, align=[Align.CENTER, Align.CENTER, Align.MIN])

batterystrap  = Pos(0, 0, -casethick) * Box(batterywidth-5, batterylength+24, batterythick+1, align=[Align.CENTER, Align.CENTER, Align.MIN])
batterystrap -= Pos(0, 0, -casethick) * Box(batterywidth+1, batterylength+1,  batterythick, align=[Align.CENTER, Align.CENTER, Align.MIN])
batterystrap -= Pos(0, +batterylength/2+3, -casethick+3) * Box(batterywidth+1, 10, batterythick, align=[Align.CENTER, Align.MIN, Align.MIN])
batterystrap -= Pos(0, -batterylength/2-3, -casethick+3) * Box(batterywidth+1, 10, batterythick, align=[Align.CENTER, Align.MAX, Align.MIN])

#battery clip holes
casebottom -= Pos(0, batterylength/2+3+4.5, -casethick) * Cylinder(radius=4.7/2, height=10)
casebottom -= Pos(0, -batterylength/2-3-4.5, -casethick) * Cylinder(radius=4.7/2, height=10)
batterystrap -= Pos(0, batterylength/2+3+4.5, -casethick) * Cylinder(radius=3.2/2, height=20)
batterystrap -= Pos(0, -batterylength/2-3-4.5, -casethick) * Cylinder(radius=3.2/2, height=20)

#screw holes for base
paraoff = 8*MM #offset distance from straight wall
diagoff = cornerchamfer+4*MM #offset distance from diagonal
casetop -= Pos(+casewidth/2-paraoff, +casedepth/2-diagoff, -casethick) * Cylinder(radius=4.7/2*MM, height=12*MM)
casetop -= Pos(-casewidth/2+paraoff, +casedepth/2-diagoff, -casethick) * Cylinder(radius=4.7/2*MM, height=12*MM)
casetop -= Pos(+casewidth/2-paraoff, -casedepth/2+diagoff, -casethick) * Cylinder(radius=4.7/2*MM, height=12*MM)
casetop -= Pos(-casewidth/2+paraoff, -casedepth/2+diagoff, -casethick) * Cylinder(radius=4.7/2*MM, height=12*MM)
casetop -= Pos(+casewidth/2-diagoff, +casedepth/2-paraoff, -casethick) * Cylinder(radius=4.7/2*MM, height=12*MM)
casetop -= Pos(-casewidth/2+diagoff, +casedepth/2-paraoff, -casethick) * Cylinder(radius=4.7/2*MM, height=12*MM)
casetop -= Pos(+casewidth/2-diagoff, -casedepth/2+paraoff, -casethick) * Cylinder(radius=4.7/2*MM, height=12*MM)
casetop -= Pos(-casewidth/2+diagoff, -casedepth/2+paraoff, -casethick) * Cylinder(radius=4.7/2*MM, height=12*MM)

casebottom -= Pos(+casewidth/2-paraoff, +casedepth/2-diagoff, -casethick-bottomthick) * Cylinder(radius=3.2/2*MM, height=22*MM)
casebottom -= Pos(-casewidth/2+paraoff, +casedepth/2-diagoff, -casethick-bottomthick) * Cylinder(radius=3.2/2*MM, height=22*MM)
casebottom -= Pos(+casewidth/2-paraoff, -casedepth/2+diagoff, -casethick-bottomthick) * Cylinder(radius=3.2/2*MM, height=22*MM)
casebottom -= Pos(-casewidth/2+paraoff, -casedepth/2+diagoff, -casethick-bottomthick) * Cylinder(radius=3.2/2*MM, height=22*MM)
casebottom -= Pos(+casewidth/2-diagoff, +casedepth/2-paraoff, -casethick-bottomthick) * Cylinder(radius=3.2/2*MM, height=22*MM)
casebottom -= Pos(-casewidth/2+diagoff, +casedepth/2-paraoff, -casethick-bottomthick) * Cylinder(radius=3.2/2*MM, height=22*MM)
casebottom -= Pos(+casewidth/2-diagoff, -casedepth/2+paraoff, -casethick-bottomthick) * Cylinder(radius=3.2/2*MM, height=22*MM)
casebottom -= Pos(-casewidth/2+diagoff, -casedepth/2+paraoff, -casethick-bottomthick) * Cylinder(radius=3.2/2*MM, height=22*MM)
casebottom -= Pos(+casewidth/2-paraoff, +casedepth/2-diagoff, -casethick-bottomthick) * Cone(bottom_radius=6.4/2*MM, top_radius=0, height=3.2*MM, align=bottomalign)
casebottom -= Pos(-casewidth/2+paraoff, +casedepth/2-diagoff, -casethick-bottomthick) * Cone(bottom_radius=6.4/2*MM, top_radius=0, height=3.2*MM, align=bottomalign)
casebottom -= Pos(+casewidth/2-paraoff, -casedepth/2+diagoff, -casethick-bottomthick) * Cone(bottom_radius=6.4/2*MM, top_radius=0, height=3.2*MM, align=bottomalign)
casebottom -= Pos(-casewidth/2+paraoff, -casedepth/2+diagoff, -casethick-bottomthick) * Cone(bottom_radius=6.4/2*MM, top_radius=0, height=3.2*MM, align=bottomalign)
casebottom -= Pos(+casewidth/2-diagoff, +casedepth/2-paraoff, -casethick-bottomthick) * Cone(bottom_radius=6.4/2*MM, top_radius=0, height=3.2*MM, align=bottomalign)
casebottom -= Pos(-casewidth/2+diagoff, +casedepth/2-paraoff, -casethick-bottomthick) * Cone(bottom_radius=6.4/2*MM, top_radius=0, height=3.2*MM, align=bottomalign)
casebottom -= Pos(+casewidth/2-diagoff, -casedepth/2+paraoff, -casethick-bottomthick) * Cone(bottom_radius=6.4/2*MM, top_radius=0, height=3.2*MM, align=bottomalign)
casebottom -= Pos(-casewidth/2+diagoff, -casedepth/2+paraoff, -casethick-bottomthick) * Cone(bottom_radius=6.4/2*MM, top_radius=0, height=3.2*MM, align=bottomalign)

#clearing room between the two hands
casetop -= Pos(+55*MM, 10*MM, -4*MM) * Box(90*MM, 60*MM, 30*MM, align=topalign)
casetop -= Pos(-55*MM, 10*MM, -4*MM) * Box(90*MM, 60*MM, 30*MM, align=topalign)
casetop -= Pos(+50*MM, -6.5*MM, -4*MM) * Box(80*MM, casedepth-60*MM, 30*MM, align=topalign)
casetop -= Pos(-50*MM, -6.5*MM, -4*MM) * Box(80*MM, casedepth-60*MM, 30*MM, align=topalign)
casetop -= Pos(0, -9*MM, -10*MM) * Box(20*MM, casedepth-70*MM, 30*MM, align=topalign)

#room for the controller
pcb = Box(pcbwidth+1, pcbdepth+0.5, 30*MM, align=topalign)
#room for pin solder on top
pcb += Pos(-pcbwidth/2 + 0.350*IN, -pcbdepth/2 + 0.092*IN, 4*MM) * Box (2.450*IN, 0.225*IN, 5*MM, align=corneralign)
#room for pcb protrusion for usb-c
pcb += Pos(-pcbwidth/2 + (0.66)*IN, -pcbdepth/2, 0) * Box(0.5*IN, pcbdepth + 0.090*IN, 0.05*IN+0.4*MM, align=[Align.CENTER, Align.MIN, Align.MAX])
#room for usb-c
pcb += Pos(-pcbwidth/2 + (0.66)*IN, -pcbdepth/2+0.8*IN, 0.130*IN) * Box(0.365*IN, pcbdepth, 0.130*IN+0.2*MM, align=[Align.CENTER, Align.MIN, Align.MAX])
#hole for rgb light
pcb += Pos(-pcbwidth/2 + 1.125*IN, -pcbdepth/2+0.8*IN, 0.130*IN) * Box(0.15*IN, pcbdepth, 0.15*IN, align=[Align.CENTER, Align.MIN, Align.MAX])

#room for most of the top components
pcb += Pos(-pcbwidth/2 + 0.215*IN, -pcbdepth/2+0.360*IN, 0.085*IN) * Box(3.225*IN, pcbdepth-0.360*IN, 5*MM, align=corneralign)
pcb += Pos(-pcbwidth/2 + 0.350*IN, -pcbdepth/2 + 0.092*IN+0.225*IN, 0.085*IN) * Box (3.000*IN, 0.225*IN, 5*MM, align=corneralign)
# screw holes, I'm only going to do the back ones
# holes are the 5mm from the edges
# m2 screws, my heatsets are 2.6mm insert dia
pcbholerad = 0.5*2.6*MM
pcb += Pos(-pcbwidth/2 + 5*MM, -pcbdepth/2 + 5*MM, 0) * Cylinder(radius=pcbholerad, height=12*MM)
pcb += Pos(+pcbwidth/2 - 5*MM, -pcbdepth/2 + 5*MM, 0) * Cylinder(radius=pcbholerad, height=12*MM)
# switch slot
# the travel is .115 inches, let's say 3mm
# the slider should be 3 long in addition, so 6mm
# and then we want 1mm extra
pcb += Pos(-(7.26+1.5)*MM, pcbdepth/2+3, 0) * Box(6*MM, 6*MM, 4*MM)
pcb += Pos(-(7.26+1.5)*MM, pcbdepth/2+3, 0) * Box(11*MM, 1*MM, 8*MM)

# switch slider
# the pin is 0.05 inches
slider = Pos(-1.5*MM, casedepth/2 - pcbdepth/2 - 3*MM, -10*MM) * Pos(-(7.26+1.5)*MM, pcbdepth/2+1.5, 0) * Box(3*MM, 3*MM, 3.6*MM)
slider += Pos(-1.5*MM, casedepth/2 - pcbdepth/2 - 3*MM, -10*MM) * Pos(-(7.26+1.5)*MM, pcbdepth/2-2.9/2, 0) * Box(11*MM, 2.9*MM, 3.6*MM)
slider -= Pos(-1.5*MM, casedepth/2 - pcbdepth/2 - 3*MM, -10*MM) * Pos(-(7.26+1.5)*MM, pcbdepth/2-2.9+1.6/2, 0) * Box(.07*IN, 1.6*MM, 3.6*MM)

casetop -= Pos(0, casedepth/2-pcbdepth/2-3*MM, -10*MM) * pcb
casetop -= Pos(0, casedepth/2-pcbdepth/2-20*MM, -10*MM) * Box(pcbwidth+1, pcbdepth, 30*MM, align=topalign)

#mounting point for light path holder
dovetailwidth = 1.1*IN
lightmount = Pos(-pcbwidth/2 + .8525*IN, casedepth/2 - 2.75*MM, -casethick+7*MM) * Box(dovetailwidth, 4*MM, 14*MM)
lightmount = chamfer(lightmount.edges().sort_by(-Axis.Z)[2], length=2*MM)
lightdovetail = Pos(-pcbwidth/2 + .8525*IN, casedepth/2 - 2.75*MM, -casethick + 6*MM) * Box(dovetailwidth-2*MM, 4*MM, 12*MM)
lightdovetail = chamfer(lightdovetail.edges().group_by(Axis.Z)[1], length=1.99*MM)
lightmount -= lightdovetail
casetop += lightmount

#light paths for pairing lights
# lights are .22 inches from the top of the pcb
# lights are .560, .755, .950, 1.145 from right of pcb
#tubes are 1.75mm tpu filament, so we'll put 2mm holes in
lightpaths  = Pos(-pcbwidth/2 + 0.560*IN, pcbdepth/2-0.22*IN, -10) * Cylinder(radius = 1*MM, height=20*MM)
lightpaths += Pos(-pcbwidth/2 + 0.755*IN, pcbdepth/2-0.22*IN, -10) * Cylinder(radius = 1*MM, height=20*MM)
lightpaths += Pos(-pcbwidth/2 + 0.950*IN, pcbdepth/2-0.22*IN, -10) * Cylinder(radius = 1*MM, height=20*MM)
lightpaths += Pos(-pcbwidth/2 + 1.145*IN, pcbdepth/2-0.22*IN, -10) * Cylinder(radius = 1*MM, height=20*MM)
lightpaths += Pos(-pcbwidth/2 + 0.560*IN, pcbdepth/2-0.22*IN, -10) * Cylinder(radius = 1*MM, height=20*MM, rotation=(-90, 0, 0))
lightpaths += Pos(-pcbwidth/2 + 0.755*IN, pcbdepth/2-0.22*IN, -10) * Cylinder(radius = 1*MM, height=20*MM, rotation=(-90, 0, 0))
lightpaths += Pos(-pcbwidth/2 + 0.950*IN, pcbdepth/2-0.22*IN, -10) * Cylinder(radius = 1*MM, height=20*MM, rotation=(-90, 0, 0))
lightpaths += Pos(-pcbwidth/2 + 1.145*IN, pcbdepth/2-0.22*IN, -10) * Cylinder(radius = 1*MM, height=20*MM, rotation=(-90, 0, 0))


lightpaths = Pos(0, casedepth/2-pcbdepth/2-3*MM, -10*MM) * lightpaths
casetop -= lightpaths

lightpathdovetail = Pos(-pcbwidth/2 + .8525*IN, casedepth/2 - 2.75*MM, -casethick + 6*MM) * Box(dovetailwidth-2*MM - .4*MM, 3.75*MM, 12*MM)
lightpathdovetail = chamfer(lightpathdovetail.edges().group_by(Axis.Z)[1], length=1.87*MM)
lightpathdovetail = lightpathdovetail - casetop
lightpathdovetail += Pos(-pcbwidth/2 + .8525*IN, casedepth/2 - 2.75*MM - .5*.35*IN, -casethick+12*MM-1*MM) * Box(dovetailwidth-6*MM-.4*MM, .35*IN, 2*MM)
lightpathdovetail = lightpathdovetail - lightpaths

#pairing button
# button is 5mm from right, 6.5mm from top of pcb
buttoncut = Pos(-pcbwidth/2+5*MM, pcbdepth/2-6.5*MM, -casethick-bottomthick) * Cone(bottom_radius=2.9*MM, top_radius=5.4*MM, height=bottomthick, align=[Align.CENTER, Align.CENTER, Align.MIN])
button    = Pos(-pcbwidth/2+5*MM, pcbdepth/2-6.5*MM, -casethick-bottomthick) * Cone(bottom_radius=2.5*MM, top_radius=5*MM, height=bottomthick, align=[Align.CENTER, Align.CENTER, Align.MIN])
button += Pos(-pcbwidth/2+5*MM, pcbdepth/2-6.5*MM, -casethick) * Cylinder(radius=3*MM, height=13.6*MM, align=[Align.CENTER, Align.CENTER, Align.MIN])
button -= Pos(-pcbwidth/2+5*MM, pcbdepth/2-6.5*MM, -casethick+13.4*MM) * Cylinder(radius=1.8*MM, height=0.2*MM, align=[Align.CENTER, Align.CENTER, Align.MIN])

buttoncut = Pos(0, casedepth/2-pcbdepth/2-3*MM)*buttoncut
button = Pos(0, casedepth/2-pcbdepth/2-3*MM)*button
casebottom -= buttoncut

button_frame = Pos(0, 0, 0) * Box(hole_width, hole_width, 50*MM)
button_frame += Pos(0, 0, -4) * Box(unit, unit, 30*MM, align=topalign)
button_frame += Rotation(180, 0, 0) * Pos(0, 0, -4) * Box(unit, unit, 30*MM, align=topalign)
button_frame += Pos(0, 0, -1) * Box(bottom_width, bottom_width, 30*MM, align=topalign)
button_frame += Rotation(180, 0, 0) * Pos(0, 0, -1) * Box(bottom_width, bottom_width, 30*MM, align=topalign)

#finger column
column  = Pos(0*unit, 0*unit, 0) * button_frame
column += Pos(0*unit, 1*unit, 0) * button_frame
column += Pos(0*unit, 2*unit, 0) * button_frame

fingercluster = column
fingercluster += Pos(-1*unit, -0.125*unit) * column
fingercluster += Pos(-2*unit, +0.125*unit) * column
fingercluster += Pos(-3*unit, -0.125*unit) * column
fingercluster += Pos(-4*unit, -0.625*unit) * column

fingercluster = Rotation(0, 0, -5) * fingercluster
thumbcluster =  Pos(0, 0*unit) * button_frame
thumbcluster += Pos(0, 1*unit) * button_frame
thumbcluster += Pos(1*unit, 0) * thumbcluster
thumbcluster += Pos(2*unit, 0) * thumbcluster
thumbcluster = Pos(-2.65*unit, -2.1*unit, 0) * thumbcluster

buttons =  Pos(-1.5*unit, 0, 0) * Rotation(0, 0, -5) * fingercluster
buttons += Pos(-1.5*unit, 0, 0) * thumbcluster

buttons += Rotation(0, 180, 0) * buttons

casetop -= Pos(0, -0.5*unit, 0) * buttons

export_step(casetop, "casetop.step")
export_step(casebottom, "casebottom.step")
export_step(batterystrap, "batterystrap.step")
export_step(button, "button.step")
export_step(slider, "switchslider.step")
export_step(lightpathdovetail, "lightpathdovetail.step")

#casetop += casebottom
casetop += slider
#casetop += lightpaths
casetop += button
casetop += lightpathdovetail

casebottom += batterystrap

#show(casetop)
show(casebottom)
