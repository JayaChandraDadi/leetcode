#include <mutex>
#include <condition_variable>
class H2O {
private:
    mutex mtx;
    condition_variable h_cv;
    condition_variable o_cv;
    int ct = 0;
public:
    H2O() {
        
    }

    void hydrogen(function<void()> releaseHydrogen) {
        unique_lock<mutex> lock(mtx);
        while(ct==2) {
            h_cv.wait(lock);
        }
        releaseHydrogen();
        ct++;
        if (ct==2) {
            lock.unlock();
            o_cv.notify_all();
        }
        //else {
            //lock.unlock();
        //}
    }

    void oxygen(function<void()> releaseOxygen) {
        unique_lock<mutex> lock(mtx);
        while(ct!=2) {
            o_cv.wait(lock);
        }
        releaseOxygen();
        ct = 0;
        lock.unlock();
        h_cv.notify_all();
    }
};