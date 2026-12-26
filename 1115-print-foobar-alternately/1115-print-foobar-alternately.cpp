#include <mutex>
#include <condition_variable>
using namespace std;
class FooBar {
private:
    int n;
    condition_variable cv1;
    condition_variable cv2;
    int flag = 0;
    mutex mtx;
public:
    FooBar(int n) {
        this->n = n;
    }

    void foo(function<void()> printFoo) {
        
        for (int i = 0; i < n; i++) {
            unique_lock<mutex> lock(mtx);
            while(flag!=0) {
                cv1.wait(lock);
            }
        	printFoo();
            flag = 1;
            cv2.notify_all();

        }
    }

    void bar(function<void()> printBar) {
        for (int i = 0; i < n; i++) {
            unique_lock<mutex> lock(mtx);
            while(flag!=1) {
                cv2.wait(lock);
            }
            printBar();
            flag = 0;
            cv1.notify_all();
        }
    }
};