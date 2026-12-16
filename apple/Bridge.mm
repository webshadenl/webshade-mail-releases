#import "Bridge.h"
#include <vector>
#include <string>
namespace node { int Start(int argc, char *argv[]); }

// The arguments belong to the embedded engine. No OS process or shell is started.
int startMailEngine(NSString *script, NSString *home, NSString *run, NSString *key) {
    unsetenv("NODE_OPTIONS");
    unsetenv("NODE_PATH");
    setenv("NODE_ENV", "production", 1);
    std::vector<std::string> args = {"node", "--jitless", script.UTF8String, home.UTF8String, run.UTF8String, key.UTF8String};
    std::vector<char> bytes;
    for (const auto& a:args) bytes.insert(bytes.end(), a.c_str(), a.c_str()+a.size()+1);
    std::vector<char *> argv;
    auto p=bytes.data();
    for (const auto& a:args) {argv.push_back(p);p+=a.size()+1;}
    argv.push_back(nullptr);
    return node::Start(static_cast<int>(args.size()),argv.data());
}
