from ursina import *
import random



class Trail(Entity):
    def __init__(self,pos):

        super().__init__(model='quad',
            texture="circle",  # Use a circular texture if you have one, or just 'quad'
            scale=random.uniform(1, 2),
            position=(pos[0],pos[1] - 0.8, .5),
            color= random.choice([color.gray, color.white, color.light_gray]),
            eternal=False,
            )
        self.pos = pos
        self.trail_particles = []

        self.lifetime = 1  # Seconds until it disappears
        self.timer = 0
        #self.alpha = self.lifetime

    def update(self):
        self.timer += time.dt

        progress = min(1.0, self.timer / self.lifetime)

        # Interpolate alpha from starting opacity (1.0) down to hidden (0.0)
        self.alpha = lerp(1.0, 0.0, progress)

        if self.timer >= self.lifetime:
            destroy(self)


def camera_shake(duration=0.2, magnitude=0.1):
    """
    Shakes the camera by moving its x and y coordinates randomly.

    :param duration: How long the shake lasts (in seconds)
    :param magnitude: How violent the shake is
    """
    initial_pos = camera.position

    # We use a list to keep track of elapsed time across fast invokes
    elapsed_time = [0.0]

    def shake_step():
        if elapsed_time[0] < duration:
            # Generate random offset
            dx = random.uniform(-magnitude, magnitude)
            dy = random.uniform(-magnitude, magnitude)

            camera.x = initial_pos.x + dx
            camera.y = initial_pos.y + dy

            # Increment time by the invoke delay
            elapsed_time[0] += 0.02
            invoke(shake_step, delay=0.02)
        else:
            # Reset camera to exactly where it started
            camera.position = initial_pos

    # Trigger the first step
    shake_step()



class ExplosionParticle(Entity):
    def __init__(self,colori, position=(0, 0, 0),texture="circle",speedi=1,speedf=2,scale=3,lifetime=1):
        super().__init__(
            model='quad',
            texture=texture,  # Use a circular texture if you have one, or just 'quad'
            scale=scale,
            position=position,
            color= lerp(colori,color.gray,random.random()),
            eternal=False,
            #parent= bullet
        )


        # Randomize direction and speed
        self.direction = Vec3(
            random.uniform(-1, 1),
            random.uniform(-1, 1),
            0
        ).normalized()

        self.speed = random.uniform(speedi, speedf)
        self.lifetime = lifetime  # Seconds until it disappears
        self.timer = 0
        self.animate_scale(0, lifetime)



    def update(self):
        self.position += self.direction * self.speed * time.dt
        self.timer += time.dt

        # Fade out effect
        #self.alpha = 1 - (self.timer / self.lifetime)


        if self.timer >= self.lifetime:
            destroy(self)





 # Scale mouse pos to world space



