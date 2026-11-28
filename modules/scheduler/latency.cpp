#include <chrono>
#include <thread>
#include <iostream>
#include <cstdlib>
#ifdef __QNXNTO__
#include <sys/neutrino.h>
#include <sys/netmgr.h>
#include <unistd.h>
#endif
int main(int argc,char** argv){
  int n=argc>1?std::atoi(argv[1]):100;
  if(n<1||n>10000)return 2;
  using C=std::chrono::steady_clock; using namespace std::chrono;
#ifdef __QNXNTO__
  const char* target="qnx";
  int ch=ChannelCreate(0); if(ch<0)return 3;
  int co=ConnectAttach(ND_LOCAL_NODE,0,ch,_NTO_SIDE_CHANNEL,0); if(co<0)return 4;
  struct _pulse pulse{};
#else
  const char* target="host";
#endif
  std::cout<<"{\"target\":\""<<target<<"\",\"deadline_ns\":1000000,\"samples_ns\":[";
  for(int i=0;i<n;i++){
    auto start=C::now();
#ifdef __QNXNTO__
    if(MsgSendPulse(co,-1,_PULSE_CODE_MINAVAIL,i)<0 || MsgReceivePulse(ch,&pulse,sizeof(pulse),nullptr)<0)return 5;
#else
    std::this_thread::sleep_for(microseconds(100));
#endif
    auto ns=duration_cast<nanoseconds>(C::now()-start).count();
    std::cout<<(i?",":"")<<ns;
  }
  std::cout<<"]}\n";
#ifdef __QNXNTO__
  ConnectDetach(co); ChannelDestroy(ch);
#endif
}
