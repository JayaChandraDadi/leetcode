#include <mutex>
#include <condition_variable>
using namespace std;
class ZeroEvenOdd {
private:
    int n;
    condition_variable cv1;
    condition_variable cv2;
    condition_variable cv3;
    mutex mtx;
    int flag = 0;
public:
    ZeroEvenOdd(int n) {
        this->n = n;
    }
    void zero(function<void(int)> printNumber) {
        for(int i=0;i<n;i++) {
            unique_lock<mutex> lock(mtx);
            while(flag!=0) {
                cv1.wait(lock);
            }
            printNumber(0);
            if (i%2==1){
                flag = 2;
                cv3.notify_one();
            }
            else {
                flag = 1;
                cv2.notify_one();
            }
        }
    }

    void even(function<void(int)> printNumber) {
        for(int i=2;i<=n;i+=2) {
            unique_lock<mutex> lock(mtx);
            while(flag!=2) {
                cv3.wait(lock);
            }
            printNumber(i);
            flag = 0;
            cv1.notify_one();

        }
    }

    void odd(function<void(int)> printNumber) {
        for(int i=1;i<=n;i+=2) {
            unique_lock<mutex> lock(mtx);
            while(flag!=1) {
                cv2.wait(lock);
            }
            printNumber(i);
            flag = 0;
            cv1.notify_one();
        }
    }
};