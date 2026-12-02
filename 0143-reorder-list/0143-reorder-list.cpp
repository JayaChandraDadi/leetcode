/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* reverse(ListNode* temp2) {
        ListNode* prev = nullptr;
        while(temp2) {
            ListNode* front = temp2->next;
            temp2->next = prev;
            prev = temp2;
            temp2 = front;
        }
        return prev;
    }
    void reorderList(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head->next;
        while(fast!=nullptr && fast->next!=nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }
        ListNode* temp1 = head;
        ListNode* temp2 = slow->next;
        slow->next = nullptr;
        temp2 = reverse(temp2);
        while(temp1 && temp2) {
            ListNode* front1 = temp1->next;
            temp1->next = temp2;
            temp1 = front1;
            ListNode* front2 = temp2->next;
            temp2->next = temp1;
            temp2 = front2;
        }
    }
};