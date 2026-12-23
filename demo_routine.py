# Demo: shop opening routine sequence (dry run)
steps=[("lights","on"),("music","Armstrong radio"),("weather","rain check")]
for i,(a,b) in enumerate(steps,1):print(i,a,b)
print("Manual priority: pause/mute overrides automation")
