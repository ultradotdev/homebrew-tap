cask "ultra-terminal" do
  version "0.6.0"
  sha256 "71544d1b847d5af060a086233297da5bb19d84ade21b99749d3cd02f037ce7a1"

  url "https://github.com/ultradotdev/ultra-terminal/releases/download/v#{version}/Ultra-Terminal-#{version}-arm64.dmg"
  name "Ultra Terminal"
  desc "Terminal with project workspaces, file editing, Git and agent sessions"
  homepage "https://github.com/ultradotdev/ultra-terminal"

  depends_on arch: :arm64
  depends_on macos: :ventura

  app "Ultra Terminal.app"
end
