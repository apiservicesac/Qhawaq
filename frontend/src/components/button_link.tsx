import type * as React from 'react'
import { Link, type LinkProps } from 'react-router-dom'
import { cn } from '@/lib/utils'
import { buttonVariants, type ButtonVariants } from './button_variants'

interface ButtonLinkProps extends LinkProps, ButtonVariants {
  icon?: React.ElementType
}

export default function ButtonLink({ children, variant, size, icon: Icon, className, ...props }: ButtonLinkProps) {
  return (
    <Link {...props} className={cn(buttonVariants({ variant, size }), className)}>
      {Icon && <Icon aria-hidden />}
      {children}
    </Link>
  )
}
