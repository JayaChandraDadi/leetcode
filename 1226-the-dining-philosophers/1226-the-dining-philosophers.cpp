#include <mutex>
class DiningPhilosophers {
private:
    mutex forks[5];
public:
    DiningPhilosophers() {
        
    }

    void wantsToEat(int philosopher,
                    function<void()> pickLeftFork,
                    function<void()> pickRightFork,
                    function<void()> eat,
                    function<void()> putLeftFork,
                    function<void()> putRightFork) {
        int left = philosopher;
        int right = (philosopher + 4) % 5;
        scoped_lock lock(forks[left],forks[right]);
        pickLeftFork();
        pickRightFork();
        eat();
        putLeftFork();
        putRightFork();
		
    }
};